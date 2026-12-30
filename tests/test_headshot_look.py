"""Player photos keep the one HoopsMatic look: face-fill photos on #f0f0f2.

Fails if a face's CSS goes back to another grey, or to a crop made here."""
import re
import unittest
from pathlib import Path

CSS = (Path(__file__).resolve().parents[1] / "assets" / "watch-guide.css").read_text(encoding="utf-8")


class HeadshotLook(unittest.TestCase):
    def test_faces_sit_on_the_approved_grey(self):
        for selector in (".av", ".pw-face"):
            rules = " ".join(re.findall(r"(?m)^" + re.escape(selector) + r"\s*\{([^}]*)\}", CSS))
            self.assertRegex(rules, r"background:\s*#f0f0f2", selector)
            self.assertNotRegex(rules, r"#e8e8ed|transform|object-position:\s*(center )?top", selector)


if __name__ == "__main__":
    unittest.main()
