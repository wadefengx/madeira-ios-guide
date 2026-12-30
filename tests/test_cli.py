"""Exercise both languages without a network connection or an Apple device."""

import plistlib
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


TOOLS = Path(__file__).resolve().parents[1] / "tools"


class LanguageTests(unittest.TestCase):
    def cli(self, script, *args, stdin="", success=True):
        result = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(TOOLS / script), *args],
            input=stdin, capture_output=True, encoding="utf-8", timeout=10,
        )
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode == 0, success, output)
        return output

    def test_default_is_chinese(self):
        default = self.cli("madeira.py", stdin="0\n")
        self.assertIn("环境检查", default)
        self.assertEqual(default, self.cli("madeira.py", "--lang", "zh", stdin="0\n"))

    def test_english_menu_uses_english_report(self):
        output = self.cli("madeira.py", "--lang", "en", stdin="5\niPad mini 8\n27.3\n")
        self.assertIn("Check compatibility", output)
        self.assertIn("A20 Pro", output)
        self.assertIn("Try in-app pairing", output)
        self.assertNotRegex(output, r"[\u4e00-\u9fff]")

    def test_device_routes(self):
        for model, os_version, zh, en in [
            ("iPhone14,5", "17.6", "停止安装", "Stop."),
            ("iPhone14,5", "18.6", "实验路线", "Experimental."),
            ("iPhone14,5", "26", "配对文件", "pairing file"),
            ("iPad mini 8", "27", "优先应用内配对", "Try in-app pairing"),
            ("unknown", "27", "待核对", "Needs review"),
        ]:
            with self.subTest(model=model, os=os_version):
                self.assertIn(zh, self.cli("compatibility.py", model, os_version))
                actual = self.cli("compatibility.py", "--lang", "en", model, os_version)
                self.assertIn(en, actual)
                self.assertNotRegex(actual, r"[\u4e00-\u9fff]")

    def test_ipa_minimum(self):
        with tempfile.TemporaryDirectory() as folder:
            ipa = Path(folder) / "sample.ipa"
            with zipfile.ZipFile(ipa, "w") as archive:
                archive.writestr("Payload/Madeira.app/Info.plist", plistlib.dumps({
                    "MinimumOSVersion": "26.0", "CFBundleShortVersionString": "0.3.30",
                    "CFBundleVersion": "330",
                }))
            output = self.cli("compatibility.py", "--lang", "en", "iPhone14,5", "18.6", "--ipa", ipa)
            self.assertIn("above your OS version", output)
            self.assertNotRegex(output, r"[\u4e00-\u9fff]")

    def test_errors_still_fail(self):
        bad_os = self.cli("compatibility.py", "--lang", "en", "iPhone14,5", "iOS 18", success=False)
        self.assertIn("Enter only the OS version", bad_os)
        bad_args = self.cli("madeira.py", "--lang", "en", "compare", success=False)
        self.assertIn("Provide two existing files", bad_args)


if __name__ == "__main__":
    unittest.main()
