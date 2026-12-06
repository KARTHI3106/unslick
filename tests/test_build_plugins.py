import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]


class BuildPluginsTests(unittest.TestCase):
    def test_both_packages_include_the_repository_license(self):
        license_text = (ROOT / "LICENSE").read_bytes()
        skill_license = "skills/unslick/LICENSE"
        self.assertEqual((ROOT / skill_license).read_bytes(), license_text)
        manifests = {"claude": ".claude-plugin/plugin.json", "openai": "plugin.json"}

        with tempfile.TemporaryDirectory() as output_dir:
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts/build_plugins.py"), "--output-dir", output_dir],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            for host, manifest_path in manifests.items():
                with self.subTest(host=host):
                    packages = list(Path(output_dir).glob(f"unslick-{host}-*.zip"))
                    self.assertEqual(len(packages), 1)
                    with ZipFile(packages[0]) as archive:
                        self.assertEqual(archive.read("LICENSE"), license_text)
                        self.assertEqual(archive.read(skill_license), license_text)
                        manifest = json.loads(archive.read(manifest_path))
                        self.assertEqual(manifest["license"], "MIT")
