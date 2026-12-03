"""Tests for timeline.py, with invented data: an account called Orbit.

Usage:
    python3 timeline_test.py
"""

import importlib.util
import pathlib
import sys

spec = importlib.util.spec_from_file_location("timeline", pathlib.Path(__file__).with_name("timeline.py"))
t = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t)

failures = []


def expect(name, condition):
    if not condition:
        failures.append(name)


DAYS = [
    {"date": "2026-11-02", "use": 40, "failures": {"upload": 2}},
    {"date": "2026-11-03", "use": 55, "failures": {"upload": 1, "search": 3}},
    {"date": "2026-11-04", "use": 12, "failures": {"upload": 230}},
    {"date": "2026-11-05", "use": 3},
]
DATA = {
    "label": 'Orbit "use" & failures',
    "days": DAYS,
    "failure_types": [{"key": "upload", "label": "upload"}, {"key": "search", "label": "search"}],
    "weeks": [{"from": "2026-11-02", "to": "2026-11-05", "label": "Week <1>", "note": "4 active", "alert": True}],
    "fixes": [{"date": "2026-11-04", "label": "upload fixed"}],
    "markers": [{"date": "2026-11-02", "lane": "voice"}, {"date": "2026-11-04", "lane": "failure"}],
}

svg = t.draw(DATA)
expect("is one svg", svg.startswith("<svg") and svg.endswith("</svg>"))
expect("label escaped", 'aria-label="Orbit &quot;use&quot; &amp; failures"' in svg)
expect("week label escaped", "Week &lt;1&gt;" in svg)
expect("markers numbered in order", ">1</text>" in svg and ">2</text>" in svg and ">3</text>" not in svg)
expect("burst clipped and labeled", ">230</text>" in svg)
expect("fix drawn", "upload fixed" in svg)
expect("grid labels round", ">50</text>" in svg and ">100</text>" in svg and "." not in svg.split('font-size="10" fill="var(--muted, #5a6561)">')[1][:4])
expect("alert week in red", 'fill="var(--bad, #a3352b)">Week' in svg)

expect("scale ignores one burst", t.failure_scale([2, 4, 230, 0]) == 5)
expect("scale floor", t.failure_scale([0, 0]) == 4)
expect("nice ceiling", [t.nice_ceiling(v) for v in (0, 7, 55, 230)] == [1, 10, 100, 250])

try:
    t.draw({"days": DAYS, "markers": [{"date": "2026-12-25", "lane": "voice"}]})
    failures.append("a marker outside the days fails")
except ValueError:
    pass

minimal = t.draw({"days": [{"date": "2026-11-02", "use": 1}]})
expect("only days is required", minimal.startswith("<svg"))

if failures:
    print("FAIL: " + ", ".join(failures))
    sys.exit(1)
print("ok")
