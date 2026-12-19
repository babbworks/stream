"""Contrast check for the mono base, read from the app's own CSS so it cannot drift.

Every theme is two colours (ink, paper); greys are color-mix gradations of them.
Each text-grade token must reach WCAG AA (4.5:1) on paper, the side panel and the
hover wash, in every theme. Rules and lines are not text and are not checked.
"""
import re
import unittest
from pathlib import Path

APP = Path(__file__).resolve().parents[1] / "app" / "index.html"


def rgb(hex_):
    return tuple(int(hex_[i:i + 2], 16) for i in (1, 3, 5))


def lum(c):
    def f(v):
        v /= 255
        return v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    r, g, b = (f(v) for v in c)
    return .2126 * r + .7152 * g + .0722 * b


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + .05) / (lb + .05)


def mix(ink, paper, pct):
    return tuple(round(i * pct / 100 + p * (100 - pct) / 100) for i, p in zip(ink, paper))


class MonoContrast(unittest.TestCase):
    css = "".join(re.findall(r"<style>(.*?)</style>", APP.read_text(encoding="utf-8"), re.S))

    @staticmethod
    def pair(text):
        ink, paper = re.search(r"--ink:(#\w+)", text), re.search(r"--paper:(#\w+)", text)
        assert ink and paper, "theme must declare --ink and --paper"
        return ink[1], paper[1]

    def themes(self):
        root = re.search(r":root\{([^}]*)\}", self.css)
        assert root, ":root block missing"
        themes = {"black-on-white": self.pair(root[1])}
        for name, body in re.findall(r"html\[data-theme=([\w-]+)\]\{([^}]*)\}", self.css):
            themes[name] = self.pair(body)
        return themes

    def percents(self):
        return {name: int(pct) for name, pct in re.findall(r"--(\w+):color-mix\(in srgb,var\(--ink\) (\d+)%", self.css)}

    def test_three_themes_declared(self):
        self.assertEqual(set(self.themes()), {"black-on-white", "black-on-green", "green-on-black"})

    def test_text_tokens_reach_aa_on_every_surface(self):
        pct = self.percents()
        for theme, (ink, paper) in self.themes().items():
            ink, paper = rgb(ink), rgb(paper)
            surfaces = {"paper": paper, "panel": mix(ink, paper, pct["panel"]), "wash": mix(ink, paper, pct["wash"])}
            tokens = {"ink": ink, **{k: mix(ink, paper, pct[k]) for k in ("g1", "dim", "faint")}}
            for tname, t in tokens.items():
                for sname, surface in surfaces.items():
                    self.assertGreaterEqual(ratio(t, surface), 4.5, f"{theme}: {tname} on {sname} = {ratio(t, surface):.2f}")


if __name__ == "__main__":
    unittest.main()
