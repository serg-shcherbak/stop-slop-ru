from __future__ import annotations

import re
import subprocess
import unittest
from pathlib import Path
from urllib.parse import unquote, urlparse


ROOT = Path(__file__).resolve().parents[1]
RUNTIME_REFERENCES = (
    "references/phrases.md",
    "references/structures.md",
    "references/examples.md",
    "references/research.md",
)
MARKDOWN_LINK = re.compile(r"!?\[[^]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)")


def local_links(path: Path) -> list[Path]:
    links: list[Path] = []
    for raw_target in MARKDOWN_LINK.findall(path.read_text(encoding="utf-8")):
        target = unquote(raw_target.split("#", maxsplit=1)[0])
        parsed = urlparse(target)
        if not target or parsed.scheme or target.startswith("//"):
            continue
        links.append((path.parent / target).resolve())
    return links


class DistributionTests(unittest.TestCase):
    def test_runtime_references_are_present_and_trackable(self) -> None:
        for relative_path in RUNTIME_REFERENCES:
            path = ROOT / relative_path
            self.assertTrue(path.is_file(), relative_path)
            ignored = subprocess.run(
                ["git", "check-ignore", "-q", "--", relative_path],
                cwd=ROOT,
                check=False,
            )
            self.assertNotEqual(ignored.returncode, 0, f"{relative_path} is ignored")

    def test_local_markdown_links_resolve(self) -> None:
        for relative_path in ("SKILL.md", "README.md"):
            path = ROOT / relative_path
            for target in local_links(path):
                self.assertTrue(target.exists(), f"{relative_path} -> {target}")

    def test_runtime_references_do_not_include_private_paths(self) -> None:
        for relative_path in RUNTIME_REFERENCES:
            content = (ROOT / relative_path).read_text(encoding="utf-8")
            self.assertNotIn("/Users/", content, relative_path)


if __name__ == "__main__":
    unittest.main()
