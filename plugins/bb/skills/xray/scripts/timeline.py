"""Draw an account's timeline as one SVG: use above the axis, failures below it, per day.

Usage:
    python3 timeline.py TIMELINE.json > chart.svg

The input is one JSON object:

    {
      "label": "Requests and failures per day of the account, 2026-10-28 to 2026-12-02",
      "days": [{"date": "2026-11-02", "use": 41, "failures": {"upload": 2}}, ...],
      "failure_types": [{"key": "upload", "label": "failed upload"}, ...],
      "weeks": [{"from": "2026-11-02", "to": "2026-11-08", "label": "Week 1",
                 "note": "24 active", "alert": false}, ...],
      "fixes": [{"date": "2026-11-25", "label": "search fixed"}, ...],
      "markers": [{"date": "2026-10-29", "lane": "voice"}, ...],
      "use_label": "requests per day",
      "failure_label": "failures seen"
    }

`days` is the only required field, one entry per day in order, with no gap. A failure type
missing from a day counts zero. `lane` is `voice`, `failure` or `product`; the markers are
numbered in the order given, which is the order of the timeline cards beside the chart.

Colors are CSS variables with a fallback (`var(--accent, #1f6b5c)`), so the SVG takes the page's
theme when the page defines them and keeps its own colors when it does not.

Standard library only.
"""

import json
import math
import sys
from html import escape

W, H = 960, 340
LEFT, RIGHT = 34, 8
TOP, AXIS, BOTTOM = 96, 226, 296
FAILURE_COLORS = ["var(--bad, #a3352b)", "#d9776d", "#efb3ab", "#f3d3ce"]
LANE_COLORS = {
    "voice": "var(--voz, #2a4f9e)",
    "failure": "var(--bad, #a3352b)",
    "product": "var(--accent, #1f6b5c)",
}


def nice_ceiling(value):
    """Round up to 1, 2, 2.5 or 5 times a power of ten, so the grid lines read as round numbers."""
    if value <= 0:
        return 1
    power = 10 ** math.floor(math.log10(value))
    for step in (1, 2, 2.5, 5, 10):
        if value <= step * power:
            return step * power
    return 10 * power


def failure_scale(totals):
    # ponytail: the scale follows the second highest day, so one burst does not flatten the
    # rest; the burst is clipped and labeled with its total. A real outlier test if this misleads.
    ranked = sorted(totals, reverse=True)
    second = ranked[1] if len(ranked) > 1 else ranked[0] if ranked else 0
    return max(4, nice_ceiling(second))


def short_date(iso):
    return f"{iso[8:10]}/{iso[5:7]}"


def draw(data):
    days = data["days"]
    if not days:
        raise ValueError("days is empty")
    types = data.get("failure_types") or sorted(
        {k for d in days for k in (d.get("failures") or {})}, key=str
    )
    types = [t if isinstance(t, dict) else {"key": t, "label": t} for t in types]
    keys = [t["key"] for t in types]

    n = len(days)
    bw = (W - LEFT - RIGHT) / n
    index = {d["date"]: i for i, d in enumerate(days)}
    use_max = nice_ceiling(max(d.get("use", 0) for d in days))
    totals = [sum((d.get("failures") or {}).get(k, 0) for k in keys) for d in days]
    fail_max = failure_scale(totals)

    def x(i):
        return LEFT + i * bw

    def y_use(v):
        return AXIS - v / use_max * (AXIS - TOP)

    def y_fail(v):
        return AXIS + min(v, fail_max) / fail_max * (BOTTOM - AXIS)

    def center(date):
        if date not in index:
            raise ValueError(f"{date} is not in days")
        return x(index[date]) + bw / 2

    out = []
    for k, week in enumerate(data.get("weeks", [])):
        xa, xb = x(index[week["from"]]), x(index[week["to"]]) + bw
        if k % 2 == 0:
            out.append(
                f'<rect x="{xa:.1f}" y="46" width="{xb - xa:.1f}" height="{BOTTOM - 46}" fill="var(--wk, #f1f3f1)"/>'
            )
        color = "var(--bad, #a3352b)" if week.get("alert") else "var(--fg, #1d2321)"
        out.append(
            f'<text x="{xa + 6:.1f}" y="60" font-size="11" font-weight="600" fill="{color}">{escape(week.get("label", ""))}</text>'
            f'<text x="{xa + 6:.1f}" y="74" font-size="10.5" fill="{color}">{escape(week.get("note", ""))}</text>'
        )

    for v in (use_max / 2, use_max):  # halves of a nice ceiling stay round
        out.append(
            f'<line x1="{LEFT}" x2="{W - RIGHT}" y1="{y_use(v):.1f}" y2="{y_use(v):.1f}" stroke="var(--line, #dfe3e0)"/>'
            f'<text x="{LEFT - 5}" y="{y_use(v) + 4:.1f}" text-anchor="end" font-size="10" fill="var(--muted, #5a6561)">{v:g}</text>'
        )
    for v in (fail_max / 2, fail_max):
        out.append(
            f'<line x1="{LEFT}" x2="{W - RIGHT}" y1="{y_fail(v):.1f}" y2="{y_fail(v):.1f}" stroke="var(--line, #dfe3e0)" stroke-dasharray="2 3"/>'
            f'<text x="{LEFT - 5}" y="{y_fail(v) + 4:.1f}" text-anchor="end" font-size="10" fill="var(--bad, #a3352b)">{v:g}</text>'
        )

    for fix in data.get("fixes", []):
        cx = center(fix["date"])
        out.append(
            f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{TOP - 6}" y2="{BOTTOM}" stroke="var(--fg, #1d2321)" stroke-dasharray="3 3"/>'
            f'<text x="{cx - 4:.1f}" y="{TOP + 4}" text-anchor="end" font-size="10" fill="var(--fg, #1d2321)">{escape(fix["label"])}</text>'
        )

    for i, day in enumerate(days):
        bx, width = x(i) + bw * 0.16, bw * 0.68
        use = day.get("use", 0)
        if use:
            out.append(
                f'<rect x="{bx:.1f}" y="{y_use(use):.1f}" width="{width:.1f}" height="{AXIS - y_use(use):.1f}" fill="var(--accent, #1f6b5c)" rx="1.5"/>'
            )
        stacked = 0
        for k, key in enumerate(keys):
            count = (day.get("failures") or {}).get(key, 0)
            if not count:
                continue
            top, bottom = y_fail(stacked), y_fail(stacked + count)
            if bottom > top:
                color = FAILURE_COLORS[min(k, len(FAILURE_COLORS) - 1)]
                out.append(
                    f'<rect x="{bx:.1f}" y="{top:.1f}" width="{width:.1f}" height="{bottom - top:.1f}" fill="{color}"/>'
                )
            stacked += count
        if totals[i] > fail_max:
            out.append(
                f'<text x="{bx + width / 2:.1f}" y="{BOTTOM + 12}" text-anchor="middle" font-size="10" font-weight="600" fill="var(--bad, #a3352b)">{totals[i]}</text>'
            )
        if i % 3 == 0 or i == n - 1:
            out.append(
                f'<text x="{bx + width / 2:.1f}" y="{H - 6}" text-anchor="middle" font-size="10" fill="var(--muted, #5a6561)">{short_date(day["date"])}</text>'
            )

    out.append(
        f'<line x1="{LEFT}" x2="{W - RIGHT}" y1="{AXIS}" y2="{AXIS}" stroke="var(--fg, #1d2321)" stroke-width="1.2"/>'
        f'<text x="{LEFT + 4}" y="{TOP + 4}" font-size="10" fill="var(--muted, #5a6561)">{escape(data.get("use_label", "use per day"))}</text>'
        f'<text x="{LEFT + 4}" y="{AXIS + 14}" font-size="10" fill="var(--bad, #a3352b)">{escape(data.get("failure_label", "failures seen"))}</text>'
    )

    for k, marker in enumerate(data.get("markers", []), 1):
        cx = center(marker["date"])
        color = LANE_COLORS.get(marker.get("lane"), "var(--muted, #5a6561)")
        out.append(
            f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="30" y2="46" stroke="{color}"/>'
            f'<circle cx="{cx:.1f}" cy="20" r="10" fill="{color}"/>'
            f'<text x="{cx:.1f}" y="24" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">{k}</text>'
        )

    label = escape(data.get("label", "Use and failures per day"), quote=True)
    return (
        f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="{label}" '
        f'style="display:block;font-family:Inter,sans-serif">{"".join(out)}</svg>'
    )


def main():
    if len(sys.argv) != 2:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        sys.exit(2)
    with open(sys.argv[1], encoding="utf-8") as f:
        print(draw(json.load(f)))


if __name__ == "__main__":
    main()
