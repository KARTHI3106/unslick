"""Freeze or verify the input files for a benchmark run."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import stat


SCHEMA_VERSION = 1
TEXT_EXTENSIONS = {
    ".csv", ".json", ".jsonl", ".md", ".py", ".toml", ".tsv", ".txt", ".yaml", ".yml"
}
DIGEST_PATTERN = re.compile(r"[0-9a-f]{64}")


def relative_name(name, *, allow_root=False):
    if allow_root and name == ".":
        return name
    if (
        not isinstance(name, str)
        or any(character in name for character in "\\:\x00")
        or any(part in {"", ".", ".."} for part in name.split("/"))
    ):
        raise ValueError(f"Expected a root-relative path with '/' separators: {name!r}")
    return name


def path_kind(path):
    try:
        mode = path.lstat().st_mode
    except (FileNotFoundError, NotADirectoryError):
        return None
    if stat.S_ISLNK(mode) or path.is_junction():
        raise ValueError(f"Links are unsupported benchmark inputs: {path}")
    if stat.S_ISREG(mode):
        return "file"
    if stat.S_ISDIR(mode):
        return "tree"
    raise ValueError(f"Expected a regular file or directory: {path}")


def input_kind(root, name):
    path = root
    kind = "tree"
    for part in Path(name).parts:
        path /= part
        kind = path_kind(path)
        if kind is None:
            return None
    if path.resolve().relative_to(root).as_posix() != name:
        return None
    return kind


def tree_files(directory):
    for child in directory.iterdir():
        if path_kind(child) == "tree":
            yield from tree_files(child)
        else:
            yield child


def file_digest(path):
    content = path.read_bytes()
    if path.suffix.lower() in TEXT_EXTENSIONS:
        try:
            content.decode("utf-8")
        except UnicodeDecodeError as error:
            raise ValueError(f"Expected UTF-8 text: {path}") from error
        content = content.replace(b"\r\n", b"\n")
    return hashlib.sha256(content).hexdigest()


def collect(root, manifest_path, trees, explicit_files):
    paths = set()
    issues = set()
    for name in trees:
        path = root / name
        if manifest_path.is_relative_to(path):
            raise ValueError(f"The manifest must be outside the input tree {name!r}")
        if input_kind(root, name) != "tree":
            issues.add(f"Missing input tree: {name}")
        else:
            paths.update(tree_files(path))
    for name in explicit_files:
        path = root / name
        if manifest_path == path:
            raise ValueError(f"The manifest cannot be an input file: {name}")
        if input_kind(root, name) != "file":
            issues.add(f"Missing file: {name}")
        else:
            paths.add(path)
    return {
        name: file_digest(root / name)
        for name in sorted(relative_name(path.relative_to(root).as_posix()) for path in paths)
    }, issues


def aggregate_digest(manifest):
    data = {key: value for key, value in manifest.items() if key != "aggregate_sha256"}
    canonical_json = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(canonical_json.encode("ascii")).hexdigest()


def freeze(root, manifest_path, trees, explicit_files):
    trees = sorted({relative_name(name, allow_root=True) for name in trees})
    explicit_files = sorted({relative_name(name) for name in explicit_files})
    files, issues = collect(root, manifest_path, trees, explicit_files)
    if issues:
        raise ValueError("\n".join(sorted(issues)))
    if not files:
        raise ValueError("Select at least one input file with --tree or --file")
    manifest = {
        "schema_version": SCHEMA_VERSION,
        "trees": trees,
        "explicit_files": explicit_files,
        "files": files,
    }
    manifest["aggregate_sha256"] = aggregate_digest(manifest)
    with manifest_path.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    return manifest


def load_manifest(manifest_path):
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    fields = {"schema_version", "trees", "explicit_files", "files", "aggregate_sha256"}
    if (
        not isinstance(manifest, dict)
        or manifest.keys() != fields
        or type(manifest["schema_version"]) is not int
        or manifest["schema_version"] != SCHEMA_VERSION
    ):
        raise ValueError("Unsupported manifest schema")
    for field in ("trees", "explicit_files"):
        names = manifest[field]
        if not isinstance(names, list):
            raise ValueError(f"Expected a list of input paths for {field}")
        if names != sorted({relative_name(name, allow_root=field == "trees") for name in names}):
            raise ValueError(f"Expected sorted, unique paths for {field}")
    files = manifest["files"]
    if not isinstance(files, dict) or not files:
        raise ValueError("Expected a nonempty mapping of file paths to SHA-256 digests")
    for name, digest in files.items():
        relative_name(name)
        if not isinstance(digest, str) or not DIGEST_PATTERN.fullmatch(digest):
            raise ValueError(f"Invalid SHA-256 digest for {name}")
    if aggregate_digest(manifest) != manifest["aggregate_sha256"]:
        raise ValueError("Manifest aggregate SHA-256 does not match its contents")
    return manifest


def verify(root, manifest_path):
    manifest = load_manifest(manifest_path)
    expected = manifest["files"]
    actual, issues = collect(root, manifest_path, manifest["trees"], manifest["explicit_files"])
    issues.update(f"Missing file: {name}" for name in expected.keys() - actual.keys())
    issues.update(f"Extra file: {name}" for name in actual.keys() - expected.keys())
    issues.update(
        f"Changed file: {name}"
        for name in expected.keys() & actual.keys()
        if actual[name] != expected[name]
    )
    if issues:
        raise ValueError("\n".join(sorted(issues)))
    return manifest


def main():
    extensions = ", ".join(sorted(TEXT_EXTENSIONS))
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog=(
            f"UTF-8 files with these extensions use CRLF-to-LF normalization: {extensions}. "
            "All other files are hashed byte for byte. Each selected tree includes every file. "
            "Store the manifest outside selected trees. The aggregate SHA-256 covers "
            "the selected paths and individual digests."
        ),
    )
    commands = parser.add_subparsers(dest="command", required=True)
    freeze_parser = commands.add_parser("freeze", help="write a new input manifest")
    verify_parser = commands.add_parser("verify", help="check the inputs against a manifest")
    for command in (freeze_parser, verify_parser):
        command.add_argument(
            "--root", type=Path, default=Path("."), help="base directory for input paths"
        )
        command.add_argument(
            "--manifest", type=Path, required=True, help="manifest path relative to the working directory"
        )
    freeze_parser.add_argument(
        "--tree", action="append", default=[], help="include a root-relative directory recursively"
    )
    freeze_parser.add_argument(
        "--file", action="append", default=[], help="include an explicit root-relative file"
    )
    args = parser.parse_args()

    try:
        root = args.root.resolve(strict=True)
        if not root.is_dir():
            raise ValueError(f"Input root is not a directory: {root}")
        manifest_path = args.manifest.resolve()
        if args.command == "freeze":
            manifest = freeze(root, manifest_path, args.tree, args.file)
            action = "Froze"
        else:
            manifest = verify(root, manifest_path)
            action = "Verified"
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"{action} {len(manifest['files'])} input files ({manifest['aggregate_sha256']})")


if __name__ == "__main__":
    main()
