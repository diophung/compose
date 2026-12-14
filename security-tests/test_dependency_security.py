"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def pins(path, package):
    text = (ROOT / path).read_text(encoding="utf-8")
    pattern = rf"^\s*{re.escape(package)}\s*==\s*([^\s#;]+)"
    return re.findall(pattern, text, re.MULTILINE | re.IGNORECASE)


class DependencySecurity(unittest.TestCase):
    def test_certifi_req_txt(self):
        values = pins("requirements.txt", "certifi")
        self.assertTrue(values, "Missing certifi req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2024.8.30"))

    def test_paramiko_req_txt(self):
        values = pins("requirements.txt", "paramiko")
        self.assertTrue(values, "Missing paramiko req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.12.0"))

    def test_pyyaml_req_txt(self):
        values = pins("requirements.txt", "pyyaml")
        self.assertTrue(values, "Missing pyyaml req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.4.1"))

    def test_urllib3_req_txt(self):
        values = pins("requirements.txt", "urllib3")
        self.assertTrue(values, "Missing urllib3 req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.26.20"))

    def test_requests_req_txt(self):
        values = pins("requirements.txt", "requests")
        self.assertTrue(values, "Missing requests req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.27.1"))


if __name__ == "__main__":
    unittest.main()
