"""Build and check the two skills-only plugin archives from this checkout."""

import argparse
import json
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "unslick"
MANIFESTS = {
    "openai": ("plugin.json", ".agents/plugins/marketplace.json"),
    "claude": (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"),
}


def read_manifest(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def skill_files():
    entry = SKILL / "SKILL.md"
    frontmatter = entry.read_text(encoding="utf-8").split("---", 2)
    if len(frontmatter) != 3 or frontmatter[0] or not all(
        re.search(rf"^{key}:\s+\S", frontmatter[1], re.MULTILINE)
        for key in ("name", "description")
    ) or not re.search(rf"^name: {re.escape(SKILL.name)}\s*$", frontmatter[1], re.MULTILINE):
        raise ValueError(f"SKILL.md must declare the {SKILL.name} name and a description")
    files = [entry]
    for folder, pattern in (("references", "*.md"), ("profiles", "*.md"), ("scripts", "*.py")):
        files.extend(sorted((SKILL / folder).rglob(pattern)))
    included = set(files)
    for file in files:
        if file.suffix != ".md":
            continue
        for link in re.findall(r"\[[^\]\n]+\]\(([^)]+)\)", file.read_text(encoding="utf-8")):
            target = link.partition("#")[0]
            if target and "://" not in target and (file.parent / target).resolve() not in included:
                raise ValueError(f"Unpackaged skill link in {file.name}: {target}")
    return sorted(file.relative_to(ROOT).as_posix() for file in files)


def package_assets(manifest, host):
    if host == "openai":
        interface = manifest["extensions"]["com.openai"]["interface"]
        paths = (interface["logo"], interface["composerIcon"])
    else:
        paths = (manifest["icon"],)
    assets = []
    for raw_path in paths:
        path = (ROOT / raw_path).resolve()
        if not path.is_relative_to(ROOT / "assets") or not path.is_file():
            raise ValueError(f"Invalid {host} icon path: {raw_path}")
        assets.append(path.relative_to(ROOT).as_posix())
    return assets


def build(output):
    shared_files = ["LICENSE", (SKILL / "LICENSE").relative_to(ROOT).as_posix(), *skill_files()]
    manifests = {host: read_manifest(files[0]) for host, files in MANIFESTS.items()}
    name = manifests["openai"]["name"]
    version = manifests["openai"]["version"]
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("Invalid plugin name")
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("Expected a major.minor.patch version")
    packages = {}
    for host, (manifest_name, marketplace_name) in MANIFESTS.items():
        manifest = manifests[host]
        if (manifest["name"], manifest["version"]) != (name, version):
            raise ValueError("OpenAI and Claude manifest names and versions must match")
        marketplace = read_manifest(marketplace_name)
        entries = [entry for entry in marketplace["plugins"] if entry["name"] == name]
        if len(entries) != 1:
            raise ValueError(f"{marketplace_name} must list the plugin once")
        source = entries[0]["source"]
        source_path = source["path"] if isinstance(source, dict) else source
        if (ROOT / source_path).resolve() != ROOT:
            raise ValueError(f"{marketplace_name} source must target the repo root")
        packages[host] = sorted({manifest_name, *shared_files, *package_assets(manifest, host)})

    output.mkdir(parents=True, exist_ok=True)
    for host, files in packages.items():
        path = output / f"{name}-{host}-{version}.zip"
        contents = {file: (ROOT / file).read_bytes() for file in files}
        with ZipFile(path, "w", ZIP_DEFLATED) as archive:
            for file, data in contents.items():
                archive.writestr(file, data)
        with ZipFile(path) as archive:
            if archive.testzip() or archive.namelist() != files or any(
                archive.read(file) != data for file, data in contents.items()
            ):
                raise ValueError(f"Archive verification failed for {path.name}")
        print(f"{path}: {len(files)} verified files")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    try:
        build(args.output_dir)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"Build failed: {error}\n")


if __name__ == "__main__":
    main()
