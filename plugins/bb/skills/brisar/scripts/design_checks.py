#!/usr/bin/env python3
"""
The design rules a script can decide with no judgment, for the rounds of /bb:brisar's
Deliver loop and its critique mode (`references/deliver-loop.md` "The checks script" is the
recipe). They run after the design critic returned, so the critic never sees them.

The input is a style snapshot of a rendered page: a JSON list of the visible text elements in
document order, each with `tag`, `text`, `color`, `background` (the effective background, the
first opaque one up the tree), `fontSize` (px) and `fontWeight`, plus an optional `selector`.
An optional `opacity` (the element's and its ancestors' opacity multiplied) fades the text
color; `background` is "image" when a background image sits under the text and
"translucent" when the first background is see-through, both skipped for contrast. `snippet` prints
the browser script that takes it.

Rules:

  contrast      text under 4.5:1 against its background, or 3:1 for large text
                (24 px and up, or 18.66 px and up at weight 700 or more). WCAG 1.4.3.
  tiny-text     text under 12 px.
  heading-skip  a heading level skipped going down (h2 then h4). WCAG 1.3.1.
  drift         a painted color or font size missing from the tokens, when `--tokens` names
                a token file (CSS, JSON, a Tailwind config or a DESIGN.md), repeated
                for each source: every hex or rgb() color in them is a token, and every
                px or rem size (rem at 16 px) on a line about type. hsl(), oklch() and named
                colors are not read. A `## Surface: <name>` section of a token file counts
                only when `--surface <name>` names it, so one surface's override is never
                a token on another screen.

Output, on stdout: {"findings": [...], "counts": {...}, "skipped": [...], "checked": N}, each
finding with `rule`, `severity`, `where`, `what` and `measured`. `skipped` names each element
a rule could not judge (a background image, a color format it cannot read, a field that is
not a number) and why: those are checked by eye, never counted as a pass. Exit 0 with findings; exit 2 on input
that cannot be read, with {"error": ...}.

Usage:
  python3 design_checks.py snippet
  python3 design_checks.py check SNAPSHOT.json [--tokens FILE ...] [--surface NAME]
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

SNIPPET = r"""() => {
  const clear = (c) => !c || c === "transparent" || /rgba\([^)]*,\s*0\)$/.test(c);
  const bgOf = (el) => {
    for (let n = el; n; n = n.parentElement) {
      const st = getComputedStyle(n);
      if (st.backgroundImage && st.backgroundImage !== "none") return "image";
      const b = st.backgroundColor;
      if (!clear(b)) return /rgba\([^)]*,\s*0?\.\d+\)$/.test(b) ? "translucent" : b;
    }
    return "rgb(255, 255, 255)";
  };
  const opacityOf = (el) => {
    let o = 1;
    for (let n = el; n; n = n.parentElement) {
      const v = parseFloat(getComputedStyle(n).opacity);
      o *= Number.isNaN(v) ? 1 : v;
    }
    return Math.round(o * 1000) / 1000;
  };
  const out = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_ELEMENT);
  for (let el = walker.currentNode; el; el = walker.nextNode()) {
    const own = [...el.childNodes]
      .filter((n) => n.nodeType === 3 && n.textContent.trim())
      .map((n) => n.textContent.trim())
      .join(" ");
    const heading = /^H[1-6]$/.test(el.tagName);
    if (!own && !heading) continue;
    const s = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    if (s.visibility === "hidden" || s.display === "none" || r.width === 0 || r.height === 0) continue;
    out.push({
      tag: el.tagName.toLowerCase(),
      text: (own || el.textContent.trim()).slice(0, 80),
      color: s.color,
      background: bgOf(el),
      opacity: opacityOf(el),
      fontSize: parseFloat(s.fontSize),
      fontWeight: parseInt(s.fontWeight, 10) || 400,
      selector: el.id ? `#${el.id}` : el.tagName.toLowerCase() + (el.classList[0] ? `.${el.classList[0]}` : ""),
    });
  }
  return JSON.stringify(out);
}"""

HEX = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b(?!\s*[{>+~\[])")
RGB = re.compile(r"rgba?\(\s*([\d.]+)[\s,]+([\d.]+)[\s,]+([\d.]+)(?:[\s,/]+([\d.]+%?))?\s*\)")
SIZE = re.compile(r"(?<![\w.-])(\d+(?:\.\d+)?)(px|rem)\b")
# A size is a font size only on a line that talks about type: spacing, radii and
# breakpoints in the same file are not allowed font sizes.
TYPE_LINE = re.compile(r"font|text|type|heading|body|caption|label|display|title|size", re.I)
HEADING = re.compile(r"h([1-6])")
SURFACE = re.compile(r"^##\s+Surface:\s*(.+?)\s*$", re.I)
SECTION = re.compile(r"^#{1,2}\s")

Color = tuple[float, float, float, float]


def parse_color(value: str) -> Color | None:
    """A CSS color as (r, g, b, alpha), or None when it is not hex or rgb()."""
    value = (value or "").strip()
    m = RGB.fullmatch(value)
    if m:
        a = m.group(4)
        try:
            alpha = 1.0 if a is None else (float(a[:-1]) / 100 if a.endswith("%") else float(a))
            return (float(m.group(1)), float(m.group(2)), float(m.group(3)), alpha)
        except ValueError:
            return None
    if HEX.fullmatch(value):
        h = value[1:]
        if len(h) in (3, 4):
            h = "".join(c * 2 for c in h)
        alpha = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)
    return None


def blend(fg: Color, bg: Color) -> Color:
    """The color a translucent foreground paints over an opaque background."""
    a = fg[3]
    return (
        fg[0] * a + bg[0] * (1 - a),
        fg[1] * a + bg[1] * (1 - a),
        fg[2] * a + bg[2] * (1 - a),
        1.0,
    )


def luminance(c: Color) -> float:
    def channel(v: float) -> float:
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4

    return 0.2126 * channel(c[0]) + 0.7152 * channel(c[1]) + 0.0722 * channel(c[2])


def contrast(fg: Color, bg: Color) -> float:
    bg = blend(bg, (255, 255, 255, 1.0)) if bg[3] < 1 else bg
    fg = blend(fg, bg) if fg[3] < 1 else fg
    hi, lo = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def is_large(size: float, weight: int) -> bool:
    return size >= 24 or (size >= 18.66 and weight >= 700)


def key(c: Color) -> tuple[int, int, int, int]:
    return (round(c[0]), round(c[1]), round(c[2]), round(c[3] * 100))


def for_surface(text: str, surface: str | None) -> str:
    """The token text a screen reads: everything outside `## Surface:` sections, plus the
    section of its own surface when it has one."""
    keep, current = [], None
    want = (surface or "").strip().lower()
    for line in text.splitlines():
        m = SURFACE.match(line)
        if m:
            current = m.group(1).strip().lower()
        elif SECTION.match(line):
            current = None
        if current is None or current == want:
            keep.append(line)
    return "\n".join(keep)


def read_tokens(text: str) -> tuple[set[tuple[int, int, int, int]], set[float]]:
    """Every color a token file names, and every size on a line about type."""
    colors = set()
    for pattern in (HEX, RGB):
        for m in pattern.finditer(text):
            c = parse_color(m.group(0))
            if c:
                colors.add(key(c))
    sizes = {
        round(float(n) * (16 if unit == "rem" else 1), 2)
        for line in text.splitlines()
        if TYPE_LINE.search(line)
        for n, unit in SIZE.findall(line)
    }
    return colors, sizes


def where(el: dict) -> str:
    sel = el.get("selector") or el.get("tag") or "?"
    text = str(el.get("text") or "").strip()
    return f'{sel} "{text[:40]}"' if text else sel


def finding(rule: str, severity: str, el: dict, what: str, measured: dict) -> dict:
    return {"rule": rule, "severity": severity, "where": where(el), "what": what, "measured": measured}


def number(value, default: float) -> float | None:
    """A numeric field, or None when the snapshot holds something else ("16px", "bold")."""
    if value is None or value == "":
        return default
    try:
        n = float(value)
    except (TypeError, ValueError):
        return None
    return n if math.isfinite(n) else None


def check(snapshot: list[dict], tokens: str | None = None) -> dict:
    findings: list[dict] = []
    skipped: list[dict] = []
    token_colors, token_sizes = read_tokens(tokens) if tokens is not None else (set(), set())
    drift_seen: set[tuple] = set()
    last_heading = 0

    for el in snapshot:
        if not isinstance(el, dict):
            continue
        tag = str(el.get("tag", "")).lower()
        text = str(el.get("text") or "").strip()
        size = number(el.get("fontSize"), 0)
        weight = number(el.get("fontWeight"), 400)
        opacity = number(el.get("opacity"), 1)
        if size is None or weight is None or opacity is None:
            skipped.append({"where": where(el), "why": "fontSize, fontWeight or opacity is not a number"})
            continue

        if text:
            fg = parse_color(str(el.get("color", "")))
            raw_bg = str(el.get("background") or "rgb(255, 255, 255)")
            bg = parse_color(raw_bg)
            if fg is None or bg is None:
                why = {"image": "background image", "translucent": "translucent background"}.get(
                    raw_bg, "a color the script cannot read"
                )
                skipped.append({"where": where(el), "why": f"contrast not computed: {why}"})
            else:
                fg = (fg[0], fg[1], fg[2], fg[3] * opacity)
                ratio = contrast(fg, bg)
                need = 3.0 if is_large(size, int(weight)) else 4.5
                if ratio < need:
                    measured = {"ratio": round(ratio, 2), "color": el.get("color"), "background": raw_bg}
                    if opacity < 1:
                        measured["opacity"] = opacity
                    what = f"text contrast {ratio:.2f}:1 is under {need}:1 (WCAG 1.4.3)"
                    findings.append(finding("contrast", "High", el, what, measured))

            if size and size < 12:
                what = f"text at {size:g} px is under 12 px"
                findings.append(finding("tiny-text", "Medium", el, what, {"fontSize": size}))

        m = HEADING.fullmatch(tag)
        if m:
            level = int(m.group(1))
            if last_heading and level > last_heading + 1:
                what = f"h{last_heading} is followed by h{level}, skipping a level (WCAG 1.3.1)"
                findings.append(finding("heading-skip", "Medium", el, what, {"from": last_heading, "to": level}))
            last_heading = level

        if tokens is None:
            continue
        for label in ("color", "background"):
            value = el.get(label)
            c = parse_color(str(value or ""))
            if c is None or c[3] == 0 or not token_colors or ("c", key(c)) in drift_seen:
                continue
            if key(c) not in token_colors:
                drift_seen.add(("c", key(c)))
                findings.append(finding("drift", "Medium", el, f"{label} {value} is not a token", {label: value}))
        if size and token_sizes and round(size, 2) not in token_sizes and ("s", size) not in drift_seen:
            drift_seen.add(("s", size))
            findings.append(finding("drift", "Medium", el, f"font size {size:g} px is not a token", {"fontSize": size}))

    counts: dict[str, int] = {}
    for f in findings:
        counts[f["rule"]] = counts.get(f["rule"], 0) + 1
    return {"findings": findings, "counts": counts, "skipped": skipped, "checked": len(snapshot)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("snippet", help="print the browser script that takes the snapshot")
    c = sub.add_parser("check", help="run the rules on a snapshot")
    c.add_argument("snapshot", type=Path)
    c.add_argument("--tokens", type=Path, action="append", help="a design source; repeat for each one")
    c.add_argument("--surface", help="the screen's surface, to read its `## Surface:` section")
    args = parser.parse_args(argv)

    if args.cmd == "snippet":
        print(SNIPPET)
        return 0
    try:
        snapshot = json.loads(args.snapshot.read_text())
        if isinstance(snapshot, str):  # the snippet returns a JSON string
            snapshot = json.loads(snapshot)
        if not isinstance(snapshot, list):
            raise ValueError("the snapshot is not a JSON list")
        tokens = (
            "\n".join(for_surface(t.read_text(), args.surface) for t in args.tokens)
            if args.tokens
            else None
        )
    except (OSError, ValueError) as e:
        print(json.dumps({"error": str(e)}))
        return 2
    print(json.dumps(check(snapshot, tokens), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
