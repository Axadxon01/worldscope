"""Line charts drawn on the server as plain SVG: no script, readable in print and PDF.

    line(series, y_fmt=..., notes=...) -> Markup

`series` is a list of {"name", "points": [(x, y), ...], "color", "dash": bool}. x is a year (int) or
an ISO date string; every series is drawn against the same axes. `notes` puts a small numbered pin on
the x axis for a year, so a table under the chart can say what happened then.
"""

from __future__ import annotations

import math
from datetime import date
from html import escape

from markupsafe import Markup

W, H = 720, 260
PAD_L, PAD_R, PAD_T, PAD_B = 62, 16, 46, 30


def _x_value(x) -> float:
    if isinstance(x, (int, float)):
        return float(x)
    d = date.fromisoformat(str(x)[:10])
    return d.year + (d.timetuple().tm_yday - 1) / 366


def _x_label(x) -> str:
    if isinstance(x, (int, float)):
        return str(int(x))
    return str(x)[:10]


def nice_ticks(lo: float, hi: float, n: int = 4, whole: bool = False) -> list[float]:
    """Round numbers for the y axis, from 0 (or below, for negative data) to just above the top.

    `whole` keeps the step at 1 or more, for counts that cannot be fractions."""
    lo = min(0.0, lo)
    if hi <= lo:
        hi = lo + 1
    raw = max((hi - lo) / n, 1.0 if whole else 0.0)
    mag = 10 ** math.floor(math.log10(raw))
    step = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw)
    start = math.floor(lo / step) * step
    ticks, v = [], start
    while v < hi + step * 0.999:
        ticks.append(round(v, 10))
        v += step
    return ticks


def line(
    series: list[dict], y_fmt=lambda v: f"{v:,.0f}", notes: dict | None = None, label: str = "", width: int = W
) -> Markup:
    series = [s for s in series if len(s.get("points") or []) >= 1]
    if not series:
        return Markup("")
    xs = [_x_value(x) for s in series for x, _ in s["points"]]
    ys = [y for s in series for _, y in s["points"]]
    x0, x1 = min(xs), max(xs)
    if x1 == x0:
        x0, x1 = x0 - 1, x1 + 1
    ticks = nice_ticks(min(ys), max(ys), whole=all(float(y).is_integer() for y in ys))
    y0, y1 = ticks[0], ticks[-1]
    iw, ih = width - PAD_L - PAD_R, H - PAD_T - PAD_B

    def sx(x) -> float:
        return PAD_L + (_x_value(x) - x0) / (x1 - x0) * iw

    def sy(y) -> float:
        return PAD_T + ih - (y - y0) / ((y1 - y0) or 1) * ih

    out = [
        f'<svg class="chart" viewBox="0 0 {width} {H}" role="img" aria-label="{escape(label)}" '
        f'preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg">'
    ]
    for t in ticks:  # grid and y labels
        y = sy(t)
        out.append(f'<line class="grid" x1="{PAD_L}" x2="{width - PAD_R}" y1="{y:.1f}" y2="{y:.1f}"/>')
        out.append(f'<text class="ax" x="{PAD_L - 8}" y="{y + 4:.1f}" text-anchor="end">{escape(y_fmt(t))}</text>')
    # x labels: years, thinned so they never crowd
    years = sorted({int(v) for v in xs})
    step = max(1, math.ceil(len(years) / 9))
    for yr in years[::step]:
        if x0 <= yr <= x1:
            out.append(f'<text class="ax" x="{sx(yr):.1f}" y="{H - 8}" text-anchor="middle">{yr}</text>')
    for n, yr in (notes or {}).items():  # pins on the axis
        if x0 <= yr <= x1:
            x = sx(yr)
            out.append(f'<line class="pin" x1="{x:.1f}" x2="{x:.1f}" y1="{PAD_T}" y2="{PAD_T + ih}"/>')
            out.append(f'<circle class="pinc" cx="{x:.1f}" cy="{PAD_T - 13}" r="8"/>')
            out.append(f'<text class="pint" x="{x:.1f}" y="{PAD_T - 9.5}" text-anchor="middle">{n}</text>')
    for s in series:
        pts = sorted(s["points"], key=lambda p: _x_value(p[0]))
        color = s.get("color", "#3b82f6")
        coords = " ".join(f"{sx(x):.1f},{sy(y):.1f}" for x, y in pts)
        if len(pts) > 1 and s.get("fill"):
            base = sy(max(y0, 0))
            out.append(
                f'<polygon class="area" fill="{color}" points="{sx(pts[0][0]):.1f},{base:.1f} {coords} '
                f'{sx(pts[-1][0]):.1f},{base:.1f}"/>'
            )
        if len(pts) > 1:
            dash = ' stroke-dasharray="5 5"' if s.get("dash") else ""
            out.append(f'<polyline class="ln" stroke="{color}"{dash} points="{coords}"/>')
        r = 3 if len(pts) < 40 else 1.6
        for x, y in pts:
            out.append(
                f'<circle class="dot" cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="{r}" fill="{color}">'
                f"<title>{escape(s['name'])} · {escape(_x_label(x))}: {escape(y_fmt(y))}</title></circle>"
            )
    # legend, top left
    lx = PAD_L
    for s in series:
        name = escape(s["name"])
        out.append(f'<rect x="{lx}" y="6" width="14" height="4" rx="2" fill="{s.get("color", "#3b82f6")}"/>')
        out.append(f'<text class="lg" x="{lx + 19}" y="12">{name}</text>')
        lx += 30 + 6.6 * len(s["name"])
    out.append("</svg>")
    return Markup("".join(out))
