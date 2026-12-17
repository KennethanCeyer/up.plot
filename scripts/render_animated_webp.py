#!/usr/bin/env python3
"""Render smooth, per-element staggered, eased animated WebP previews for up.plot charts.

Animates individual semantic SVG DOM nodes (path stroke-dashoffset draws, baseline bar growth,
vertex-morphing radar polygons, diagonal heatmap waves, directional waterfall bars, sliding table
rows, staggered range dumbbells) with cubic-bezier easing and opacity fades — zero flat crop wipes.
"""
import copy
import math
import os
import re
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)

CHARTS = [
    ("chart_line", "line"),
    ("chart_bar", "bar"),
    ("chart_bubble", "bubble"),
    ("chart_hist", "hist"),
    ("chart_heatmap", "heatmap"),
    ("chart_candle", "stock"),
    ("chart_radar", "radar"),
    ("chart_world", "world"),
    ("chart_funnel", "funnel"),
    ("chart_range", "range"),
    ("chart_treemap", "treemap"),
    ("chart_tree", "tree"),
    ("chart_graph", "graph"),
    ("chart_waterfall", "waterfall"),
    ("chart_violin", "violin"),
    ("chart_table", "table"),
    ("chart_scatter_stats", "bubble"),
    ("chart_diff", "bar"),
    ("chart_hbar_stats", "bar"),
    ("custom_bullet", "bullet"),
    ("custom_dashboard", "dashboard"),
]


def clamp01(v):
    return 0.0 if v < 0.0 else (1.0 if v > 1.0 else v)


def ease_out_cubic(t):
    u = clamp01(t)
    return 1.0 - (1.0 - u) ** 3


def ease_out_quart(t):
    u = clamp01(t)
    return 1.0 - (1.0 - u) ** 4


def ease_out_back(t, overshoot=1.35):
    u = clamp01(t)
    c3 = overshoot + 1.0
    return 1.0 + c3 * ((u - 1.0) ** 3) + overshoot * ((u - 1.0) ** 2)


def window_t(t, start, dur):
    if dur <= 1e-6:
        return 1.0 if t >= start else 0.0
    return clamp01((t - start) / dur)


def tag_name(el):
    return el.tag.split("}")[-1]


def has_class(el, cls):
    c = el.attrib.get("class", "")
    return cls in c.split()


def get_float(el, attr, default=0.0):
    v = el.attrib.get(attr)
    if v is None:
        return default
    try:
        return float(v)
    except ValueError:
        return default


def set_opacity(el, val):
    v = clamp01(val)
    el.set("opacity", f"{v:.3f}")


def parse_path_segments(d):
    """Parse M/L/Q/C SVG path string into dense sampled polyline points [(x, y), ...]."""
    tokens = re.findall(r"[MLQCZmlqcz]|[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", d)
    pts = []
    i = 0
    cmd = None
    cx, cy = 0.0, 0.0
    while i < len(tokens):
        tk = tokens[i]
        if tk.isalpha():
            cmd = tk
            i += 1
            if cmd in ("Z", "z"):
                continue
        if cmd == "M" and i + 1 < len(tokens):
            cx, cy = float(tokens[i]), float(tokens[i + 1])
            pts.append((cx, cy))
            i += 2
            cmd = "L"
        elif cmd == "L" and i + 1 < len(tokens):
            nx, ny = float(tokens[i]), float(tokens[i + 1])
            pts.append((nx, ny))
            cx, cy = nx, ny
            i += 2
        elif cmd == "Q" and i + 3 < len(tokens):
            x1, y1 = float(tokens[i]), float(tokens[i + 1])
            x2, y2 = float(tokens[i + 2]), float(tokens[i + 3])
            steps = 12
            for s in range(1, steps + 1):
                u = s / float(steps)
                om = 1.0 - u
                px = om * om * cx + 2 * om * u * x1 + u * u * x2
                py = om * om * cy + 2 * om * u * y1 + u * u * y2
                pts.append((px, py))
            cx, cy = x2, y2
            i += 4
        elif cmd == "C" and i + 5 < len(tokens):
            x1, y1 = float(tokens[i]), float(tokens[i + 1])
            x2, y2 = float(tokens[i + 2]), float(tokens[i + 3])
            x3, y3 = float(tokens[i + 4]), float(tokens[i + 5])
            steps = 12
            for s in range(1, steps + 1):
                u = s / float(steps)
                om = 1.0 - u
                px = (om ** 3) * cx + 3 * (om ** 2) * u * x1 + 3 * om * (u ** 2) * x2 + (u ** 3) * x3
                py = (om ** 3) * cy + 3 * (om ** 2) * u * y1 + 3 * om * (u ** 2) * y2 + (u ** 3) * y3
                pts.append((px, py))
            cx, cy = x3, y3
            i += 6
        else:
            i += 1
    return pts


def path_length_and_prefix(d):
    pts = parse_path_segments(d)
    if len(pts) < 2:
        return 1.0, pts, [0.0]
    cum = [0.0]
    total = 0.0
    for i in range(1, len(pts)):
        dx = pts[i][0] - pts[i - 1][0]
        dy = pts[i][1] - pts[i - 1][1]
        total += math.hypot(dx, dy)
        cum.append(total)
    return max(1.0, total), pts, cum


def partial_path_d(pts, cum, frac):
    """Build exact partial polyline path up to arc-length fraction frac (preserves dash patterns!)."""
    if len(pts) < 2 or frac <= 0.001:
        if pts:
            return f"M {pts[0][0]:.1f} {pts[0][1]:.1f}"
        return ""
    total = cum[-1]
    target = clamp01(frac) * total
    out = [f"M {pts[0][0]:.1f} {pts[0][1]:.1f}"]
    for i in range(1, len(pts)):
        if cum[i] <= target:
            out.append(f"L {pts[i][0]:.1f} {pts[i][1]:.1f}")
        else:
            seg = max(1e-6, cum[i] - cum[i - 1])
            a = clamp01((target - cum[i - 1]) / seg)
            px = pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * a
            py = pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * a
            out.append(f"L {px:.1f} {py:.1f}")
            break
    return " ".join(out)


def animate_path_draw(el, cache, progress):
    """Smoothly draw an SVG path along its real arc length with fade-in."""
    eid = id(el)
    if eid not in cache:
        d = el.attrib.get("d", "")
        cache[eid] = (d, *path_length_and_prefix(d))
    orig_d, total_len, pts, cum = cache[eid]
    e = ease_out_cubic(progress)
    if progress <= 0.001:
        set_opacity(el, 0.0)
        return
    set_opacity(el, min(1.0, progress * 3.2))
    if "stroke-dasharray" in el.attrib:
        # Preserve native dashed stroke style by truncating the geometry cleanly
        el.set("d", partial_path_d(pts, cum, e))
    else:
        el.set("stroke-dasharray", f"{total_len:.1f} {total_len:.1f}")
        el.set("stroke-dashoffset", f"{total_len * (1.0 - e):.1f}")


def animate_frame(base_root, mode, t, cache):
    root = copy.deepcopy(base_root)
    # Build mapping from deepcopy elements to stable keys using tree traversal index
    elems = list(root.iter())

    if mode == "line":
        for idx, el in enumerate(elems):
            tg = tag_name(el)
            if tg == "g" and has_class(el, "up-ref-line"):
                e = ease_out_cubic(window_t(t, 0.04, 0.28))
                set_opacity(el, e)
            elif tg == "g" and "data-series-group" in el.attrib:
                si = int(el.attrib["data-series-group"])
                s_start = si * 0.14
                s_dur = 0.54
                children = list(el)
                circles = [c for c in children if tag_name(c) == "circle"]
                n_pts = max(1, len(circles))
                for ch in children:
                    ctg = tag_name(ch)
                    if ctg == "path" and has_class(ch, "up-area-fill"):
                        u = window_t(t, s_start + 0.10, 0.56)
                        orig_op = get_float(ch, "fill-opacity", 0.06)
                        ch.set("fill-opacity", f"{orig_op * ease_out_cubic(u):.4f}")
                    elif ctg == "path" and has_class(ch, "up-line-path"):
                        key = ("line", si, ch.attrib.get("data-series", ""))
                        if key not in cache:
                            d = ch.attrib.get("d", "")
                            cache[key] = (d, *path_length_and_prefix(d))
                        orig_d, total_len, pts, cum = cache[key]
                        u = window_t(t, s_start, s_dur)
                        e = ease_out_cubic(u)
                        if u <= 0.001:
                            set_opacity(ch, 0.0)
                        else:
                            set_opacity(ch, min(1.0, u * 3.0))
                            if "stroke-dasharray" in ch.attrib:
                                ch.set("d", partial_path_d(pts, cum, e))
                            else:
                                ch.set("stroke-dasharray", f"{total_len:.1f} {total_len:.1f}")
                                ch.set("stroke-dashoffset", f"{total_len * (1.0 - e):.1f}")
                    elif ctg == "circle" and has_class(ch, "up-mark"):
                        pi = int(ch.attrib.get("data-idx", "0"))
                        pt_start = s_start + (pi / float(max(1, n_pts - 1))) * (s_dur * 0.88)
                        u = window_t(t, pt_start, 0.16)
                        orig_r = get_float(ch, "r", 3.4)
                        sc = max(0.01, ease_out_back(u, 1.2)) if u > 0.0 else 0.0
                        ch.set("r", f"{orig_r * sc:.2f}")
                        set_opacity(ch, ease_out_cubic(min(1.0, u * 1.8)))
            elif tg == "g" and has_class(el, "up-annotation"):
                u = window_t(t, 0.72, 0.24)
                e = ease_out_cubic(u)
                set_opacity(el, e)
                el.set("transform", f"translate(0, {6.0 * (1.0 - e):.2f})")

    elif mode == "bar":
        for el in elems:
            tg = tag_name(el)
            if tg == "g" and "data-series-group" in el.attrib:
                si = int(el.attrib["data-series-group"])
                for ch in list(el):
                    if tag_name(ch) == "rect" and has_class(ch, "up-mark"):
                        ci = int(ch.attrib.get("data-idx", "0"))
                        base_y = get_float(ch, "data-basey", 404.0)
                        orig_h = get_float(ch, "height", 0.0)
                        orig_y = get_float(ch, "y", base_y)
                        start = ci * 0.10 + si * 0.045
                        u = window_t(t, start, 0.36)
                        e = ease_out_cubic(u)
                        cur_h = max(0.0, orig_h * e)
                        cur_y = base_y - cur_h if orig_y <= base_y else base_y
                        ch.set("y", f"{cur_y:.1f}")
                        ch.set("height", f"{cur_h:.1f}")
                        set_opacity(ch, min(1.0, u * 2.2))
            elif tg == "text" and has_class(el, "up-focal-lbl"):
                u = window_t(t, 0.74, 0.22)
                e = ease_out_cubic(u)
                set_opacity(el, e)
                el.set("transform", f"translate(0, {5.0 * (1.0 - e):.2f})")

    elif mode == "hist":
        for el in elems:
            tg = tag_name(el)
            if tg == "rect" and has_class(el, "up-mark") and "data-basey" in el.attrib:
                bi = int(el.attrib.get("data-idx", "0"))
                base_y = get_float(el, "data-basey", 404.0)
                orig_h = get_float(el, "height", 0.0)
                u = window_t(t, bi * 0.05, 0.36)
                e = ease_out_cubic(u)
                cur_h = orig_h * e
                el.set("y", f"{base_y - cur_h:.1f}")
                el.set("height", f"{cur_h:.1f}")
                set_opacity(el, min(1.0, u * 2.2))
            elif tg == "path" and has_class(el, "up-line-path"):
                key = ("hist_kde",)
                if key not in cache:
                    d = el.attrib.get("d", "")
                    cache[key] = (d, *path_length_and_prefix(d))
                _, total_len, _, _ = cache[key]
                u = window_t(t, 0.34, 0.54)
                e = ease_out_cubic(u)
                if u <= 0.001:
                    set_opacity(el, 0.0)
                else:
                    set_opacity(el, min(1.0, u * 3.0))
                    el.set("stroke-dasharray", f"{total_len:.1f} {total_len:.1f}")
                    el.set("stroke-dashoffset", f"{total_len * (1.0 - e):.1f}")

    elif mode == "bubble":
        for el in elems:
            tg = tag_name(el)
            if tg == "g" and has_class(el, "up-ref-line"):
                set_opacity(el, ease_out_cubic(window_t(t, 0.05, 0.26)))
            elif tg == "g" and "data-series-group" in el.attrib:
                si = int(el.attrib["data-series-group"])
                for ch in list(el):
                    ctg = tag_name(ch)
                    if ctg == "circle" and (has_class(ch, "up-mark") or has_class(ch, "up-bubble-dot")):
                        pi = int(ch.attrib.get("data-idx", "0"))
                        u = window_t(t, si * 0.16 + pi * 0.09, 0.32)
                        orig_r = get_float(ch, "r", 4.0)
                        sc = max(0.0, ease_out_back(u, 1.25)) if u > 0.0 else 0.0
                        ch.set("r", f"{orig_r * sc:.2f}")
                        set_opacity(ch, ease_out_cubic(min(1.0, u * 1.8)))
                    elif ctg == "text" and has_class(ch, "up-focal-lbl"):
                        u = window_t(t, 0.70, 0.22)
                        e = ease_out_cubic(u)
                        set_opacity(ch, e)
                        ch.set("transform", f"translate({-4.0 * (1.0 - e):.2f}, 0)")

    elif mode == "range":
        for el in elems:
            if tag_name(el) == "g" and has_class(el, "up-range-row"):
                ri = int(el.attrib.get("data-row", "0"))
                r_start = ri * 0.10
                for ch in list(el):
                    ctg = tag_name(ch)
                    if ctg == "circle" and has_class(ch, "up-range-lo"):
                        u = window_t(t, r_start, 0.18)
                        orig_r = get_float(ch, "r", 4.6)
                        ch.set("r", f"{orig_r * max(0.0, ease_out_back(u, 1.2)) if u > 0 else 0.0:.2f}")
                        set_opacity(ch, ease_out_cubic(min(1.0, u * 2.0)))
                    elif ctg == "line" and has_class(ch, "up-range-bar"):
                        u = window_t(t, r_start + 0.05, 0.32)
                        e = ease_out_cubic(u)
                        x1 = get_float(ch, "x1", 0.0)
                        x2 = get_float(ch, "x2", 0.0)
                        ch.set("x2", f"{x1 + (x2 - x1) * e:.1f}")
                        set_opacity(ch, min(1.0, u * 3.0))
                    elif ctg == "circle" and has_class(ch, "up-range-hi"):
                        u = window_t(t, r_start + 0.26, 0.18)
                        orig_r = get_float(ch, "r", 5.0)
                        ch.set("r", f"{orig_r * max(0.0, ease_out_back(u, 1.25)) if u > 0 else 0.0:.2f}")
                        set_opacity(ch, ease_out_cubic(min(1.0, u * 2.0)))
                    elif ctg == "text" and has_class(ch, "up-range-lbl"):
                        u = window_t(t, r_start + 0.30, 0.22)
                        e = ease_out_cubic(u)
                        set_opacity(ch, e)
                        ch.set("transform", f"translate(0, {4.0 * (1.0 - e):.2f})")

    elif mode == "funnel":
        for el in elems:
            tg = tag_name(el)
            if tg == "g" and has_class(el, "up-funnel-head"):
                st = int(el.attrib.get("data-stage", "0"))
                u = window_t(t, st * 0.11, 0.26)
                e = ease_out_cubic(u)
                set_opacity(el, e)
                el.set("transform", f"translate(0, {6.0 * (1.0 - e):.2f})")
            elif tg == "rect" and has_class(el, "up-funnel-bar"):
                st = int(el.attrib.get("data-stage", "0"))
                base_y = get_float(el, "data-basey", 416.0)
                orig_h = get_float(el, "height", 0.0)
                u = window_t(t, st * 0.11 + 0.04, 0.36)
                e = ease_out_cubic(u)
                cur_h = orig_h * e
                el.set("y", f"{base_y - cur_h:.1f}")
                el.set("height", f"{cur_h:.1f}")
                set_opacity(el, min(1.0, u * 2.4))
            elif tg == "g" and has_class(el, "up-funnel-flow"):
                st = int(el.attrib.get("data-stage", "0"))
                u = window_t(t, (st + 1) * 0.11 + 0.14, 0.28)
                set_opacity(el, ease_out_cubic(u))
            elif tg == "text" and has_class(el, "up-funnel-foot"):
                st = int(el.attrib.get("data-stage", "0"))
                u = window_t(t, st * 0.11 + 0.24, 0.20)
                set_opacity(el, ease_out_cubic(u))

    elif mode == "heatmap":
        for el in elems:
            tg = tag_name(el)
            if tg == "rect" and has_class(el, "up-mark") and "data-row" in el.attrib:
                r = int(el.attrib["data-row"])
                c = int(el.attrib["data-col"])
                u = window_t(t, (r + c) * 0.045, 0.30)
                e = ease_out_cubic(u)
                x = get_float(el, "x")
                y = get_float(el, "y")
                w = get_float(el, "width")
                h = get_float(el, "height")
                cx, cy = x + w * 0.5, y + h * 0.5
                sc = 0.80 + 0.20 * e
                el.set("transform", f"translate({cx:.1f},{cy:.1f}) scale({sc:.3f}) translate({-cx:.1f},{-cy:.1f})")
                set_opacity(el, e)
            elif tg == "text" and has_class(el, "up-cell-lbl"):
                r = int(el.attrib["data-row"])
                c = int(el.attrib["data-col"])
                u = window_t(t, (r + c) * 0.045 + 0.10, 0.22)
                set_opacity(el, ease_out_cubic(u))

    elif mode == "stock":
        for el in elems:
            tg = tag_name(el)
            if tg == "g" and has_class(el, "up-stock-bar"):
                st = int(el.attrib.get("data-step", "0"))
                u = window_t(t, st * 0.048, 0.30)
                e = ease_out_cubic(u)
                for ch in list(el):
                    ctg = tag_name(ch)
                    if ctg == "line" and has_class(ch, "up-stock-wick"):
                        y1 = get_float(ch, "y1")
                        y2 = get_float(ch, "y2")
                        my = (y1 + y2) * 0.5
                        ch.set("y1", f"{my + (y1 - my) * e:.1f}")
                        ch.set("y2", f"{my + (y2 - my) * e:.1f}")
                        set_opacity(ch, min(1.0, u * 2.5))
                    elif ctg == "rect" and has_class(ch, "up-stock-body"):
                        y = get_float(ch, "y")
                        h = get_float(ch, "height")
                        my = y + h * 0.5
                        cur_h = h * e
                        ch.set("y", f"{my - cur_h * 0.5:.1f}")
                        ch.set("height", f"{cur_h:.1f}")
                        set_opacity(ch, min(1.0, u * 2.5))
                    elif ctg == "rect" and has_class(ch, "up-stock-vol"):
                        base_y = get_float(ch, "data-basey", 412.0)
                        h = get_float(ch, "height")
                        cur_h = h * e
                        ch.set("y", f"{base_y - cur_h:.1f}")
                        ch.set("height", f"{cur_h:.1f}")
                        set_opacity(ch, min(1.0, u * 2.5))
            elif tg == "g" and has_class(el, "up-stock-last"):
                u = window_t(t, 0.68, 0.26)
                set_opacity(el, ease_out_cubic(u))

    elif mode == "radar":
        for el in elems:
            if tag_name(el) == "g" and "data-series-group" in el.attrib:
                si = int(el.attrib["data-series-group"])
                cx = get_float(el, "data-cx", 360.8)
                cy = get_float(el, "data-cy", 257.6)
                u = window_t(t, si * 0.18, 0.54)
                e = ease_out_cubic(u)
                for ch in list(el):
                    ctg = tag_name(ch)
                    if ctg == "polygon" and has_class(ch, "up-radar-poly"):
                        raw = ch.attrib.get("points", "").strip().split()
                        new_pts = []
                        for tok in raw:
                            px, py = map(float, tok.split(","))
                            nx = cx + (px - cx) * e
                            ny = cy + (py - cy) * e
                            new_pts.append(f"{nx:.1f},{ny:.1f}")
                        ch.set("points", " ".join(new_pts))
                        set_opacity(ch, min(1.0, u * 2.2))
                    elif ctg == "circle" and has_class(ch, "up-radar-dot"):
                        px = get_float(ch, "cx", cx)
                        py = get_float(ch, "cy", cy)
                        orig_r = get_float(ch, "r", 3.8)
                        ch.set("cx", f"{cx + (px - cx) * e:.1f}")
                        ch.set("cy", f"{cy + (py - cy) * e:.1f}")
                        di = int(ch.attrib.get("data-idx", "0"))
                        du = window_t(t, si * 0.18 + 0.18 + di * 0.04, 0.22)
                        ch.set("r", f"{orig_r * max(0.0, ease_out_back(du, 1.2)) if du > 0 else 0.0:.2f}")
                        set_opacity(ch, ease_out_cubic(min(1.0, du * 2.0)))

    elif mode == "world":
        # Order continents from lowest value to highest focal peak (AF, SA, OC, EU, NA, AS)
        order_map = {3: 0, 1: 1, 5: 2, 2: 3, 0: 4, 4: 5}
        for el in elems:
            tg = tag_name(el)
            if tg == "path" and has_class(el, "up-map-region"):
                ri = int(el.attrib.get("data-region", "0"))
                seq = order_map.get(ri, ri)
                u = window_t(t, seq * 0.09, 0.34)
                set_opacity(el, 0.12 + 0.88 * ease_out_cubic(u))
            elif tg == "g" and has_class(el, "up-map-badge"):
                ri = int(el.attrib.get("data-region", "0"))
                seq = order_map.get(ri, ri)
                u = window_t(t, seq * 0.09 + 0.14, 0.26)
                e = ease_out_cubic(u)
                set_opacity(el, e)
                el.set("transform", f"translate(0, {6.0 * (1.0 - e):.2f})")

    elif mode == "waterfall":
        for el in elems:
            if tag_name(el) == "g" and has_class(el, "up-wf-step"):
                st = int(el.attrib.get("data-step", "0"))
                u = window_t(t, st * 0.11, 0.34)
                e = ease_out_cubic(u)
                for ch in list(el):
                    ctg = tag_name(ch)
                    if ctg == "rect" and has_class(ch, "up-wf-bar"):
                        y0 = get_float(ch, "data-y0", 402.0)
                        top_y = get_float(ch, "y", y0)
                        h = get_float(ch, "height", 0.0)
                        cur_h = h * e
                        # Grow upward if bar is above y0, downward if below y0
                        cur_y = y0 - cur_h if top_y < y0 - 0.5 else y0
                        ch.set("y", f"{cur_y:.1f}")
                        ch.set("height", f"{cur_h:.1f}")
                        set_opacity(ch, min(1.0, u * 2.5))
                    elif ctg == "text" and has_class(ch, "up-wf-lbl"):
                        lu = window_t(t, st * 0.11 + 0.18, 0.20)
                        le = ease_out_cubic(lu)
                        set_opacity(ch, le)
                        ch.set("transform", f"translate(0, {4.0 * (1.0 - le):.2f})")
                    elif ctg == "line" and has_class(ch, "up-wf-bridge"):
                        bu = window_t(t, st * 0.11 + 0.24, 0.16)
                        be = ease_out_cubic(bu)
                        x1 = get_float(ch, "x1")
                        x2 = get_float(ch, "x2")
                        ch.set("x2", f"{x1 + (x2 - x1) * be:.1f}")
                        set_opacity(ch, be)

    elif mode == "table":
        for el in elems:
            if tag_name(el) == "g" and has_class(el, "up-table-row"):
                ri = int(el.attrib.get("data-row", "0"))
                u = window_t(t, ri * 0.10, 0.34)
                e = ease_out_cubic(u)
                set_opacity(el, e)
                el.set("transform", f"translate(0, {8.0 * (1.0 - e):.2f})")

    elif mode == "treemap":
        for el in elems:
            if tag_name(el) == "g" and has_class(el, "up-treemap-tile"):
                ti = int(el.attrib.get("data-tile", "0"))
                u = window_t(t, ti * 0.08, 0.34)
                e = ease_out_cubic(u)
                rect = next((c for c in list(el) if tag_name(c) == "rect"), None)
                if rect is not None:
                    cx = get_float(rect, "x") + get_float(rect, "width") * 0.5
                    cy = get_float(rect, "y") + get_float(rect, "height") * 0.5
                    sc = 0.90 + 0.10 * e
                    el.set("transform", f"translate({cx:.1f},{cy:.1f}) scale({sc:.3f}) translate({-cx:.1f},{-cy:.1f})")
                set_opacity(el, e)

    elif mode == "tree":
        for idx, el in enumerate(elems):
            tg = tag_name(el)
            if tg == "path" and has_class(el, "up-tree-edge"):
                dp = int(el.attrib.get("data-depth", "1"))
                key = ("tree_edge", idx)
                if key not in cache:
                    d = el.attrib.get("d", "")
                    cache[key] = (d, *path_length_and_prefix(d))
                _, total_len, _, _ = cache[key]
                u = window_t(t, (dp - 1) * 0.28 + 0.10, 0.34)
                e = ease_out_cubic(u)
                if u <= 0.001:
                    set_opacity(el, 0.0)
                else:
                    set_opacity(el, 0.75 * min(1.0, u * 2.5))
                    el.set("stroke-dasharray", f"{total_len:.1f} {total_len:.1f}")
                    el.set("stroke-dashoffset", f"{total_len * (1.0 - e):.1f}")
            elif tg == "g" and has_class(el, "up-tree-node"):
                dp = int(el.attrib.get("data-depth", "0"))
                u = window_t(t, dp * 0.28, 0.26)
                e = ease_out_cubic(u)
                set_opacity(el, e)
                el.set("transform", f"translate({-6.0 * (1.0 - e):.2f}, 0)")

    elif mode == "graph":
        for idx, el in enumerate(elems):
            tg = tag_name(el)
            if tg == "path" and has_class(el, "up-graph-edge"):
                st = int(el.attrib.get("data-step", "0"))
                key = ("graph_edge", idx)
                if key not in cache:
                    d = el.attrib.get("d", "")
                    cache[key] = (d, *path_length_and_prefix(d))
                _, total_len, _, _ = cache[key]
                u = window_t(t, st * 0.11 + 0.08, 0.28)
                e = ease_out_cubic(u)
                if u <= 0.001:
                    set_opacity(el, 0.0)
                else:
                    set_opacity(el, min(1.0, u * 2.6))
                    el.set("stroke-dasharray", f"{total_len:.1f} {total_len:.1f}")
                    el.set("stroke-dashoffset", f"{total_len * (1.0 - e):.1f}")
            elif tg == "g" and has_class(el, "up-graph-node"):
                st = int(el.attrib.get("data-step", "0"))
                u = window_t(t, st * 0.11, 0.26)
                e = ease_out_cubic(u)
                set_opacity(el, e)
                el.set("transform", f"translate(0, {5.0 * (1.0 - e):.2f})")

    elif mode == "violin":
        for el in elems:
            if tag_name(el) == "g" and "data-series-group" in el.attrib:
                si = int(el.attrib["data-series-group"])
                start = si * 0.16
                for ch in list(el):
                    ctg = tag_name(ch)
                    if ctg == "polygon" and has_class(ch, "up-violin-body"):
                        cx = get_float(ch, "data-cx", 410.0)
                        u = window_t(t, start, 0.42)
                        e = ease_out_cubic(u)
                        sx = max(0.02, e)
                        ch.set("transform", f"translate({cx:.1f},0) scale({sx:.3f},1) translate({-cx:.1f},0)")
                        set_opacity(ch, e)
                    elif ctg in ("line", "circle", "text") and (has_class(ch, "up-violin-iqr") or has_class(ch, "up-violin-med") or has_class(ch, "up-focal-lbl")):
                        u = window_t(t, start + 0.24, 0.24)
                        set_opacity(ch, ease_out_cubic(u))

    elif mode == "bullet":
        for el in elems:
            if has_class(el, "up-custom-mark"):
                idx = int(el.attrib.get("data-idx", "0"))
                tg = tag_name(el)
                if idx == 2 and tg == "rect":
                    # Actual value bar grows left-to-right with easeOutCubic
                    orig_w = get_float(el, "width")
                    u = window_t(t, 0.08, 0.56)
                    el.set("width", f"{orig_w * ease_out_cubic(u):.1f}")
                    set_opacity(el, min(1.0, u * 3.0))
                elif idx == 3 and tg == "line":
                    u = window_t(t, 0.44, 0.22)
                    set_opacity(el, ease_out_cubic(u))
                elif idx == 4 and tg == "circle":
                    orig_r = get_float(el, "r", 4.8)
                    u = window_t(t, 0.56, 0.22)
                    el.set("r", f"{orig_r * max(0.0, ease_out_back(u, 1.3)) if u > 0 else 0.0:.2f}")
                    set_opacity(el, ease_out_cubic(min(1.0, u * 2.0)))
                elif idx >= 8 and tg == "text":
                    u = window_t(t, 0.62, 0.24)
                    e = ease_out_cubic(u)
                    set_opacity(el, e)
                    el.set("transform", f"translate(0, {4.0 * (1.0 - e):.2f})")

    elif mode == "dashboard":
        for el in elems:
            if tag_name(el) == "g" and has_class(el, "up-subplot-panel"):
                pi = int(el.attrib.get("data-panel", "0"))
                u = window_t(t, pi * 0.14, 0.40)
                e = ease_out_cubic(u)
                orig_tf = el.attrib.get("transform", "")
                el.set("transform", f"translate(0,{10.0 * (1.0 - e):.2f}) {orig_tf}")
                set_opacity(el, e)

    return ET.tostring(root, encoding="unicode")


def render_animated_webp(svg_path, webp_path, mode):
    with open(svg_path, encoding="utf-8") as f:
        svg_text = f.read()
    base_root = ET.fromstring(svg_text)
    cache = {}

    anim_frames = 30
    hold_frames = 28
    with tempfile.TemporaryDirectory() as td:
        for i in range(anim_frames):
            t = i / float(anim_frames - 1)
            frame_svg = animate_frame(base_root, mode, t, cache)
            with open(os.path.join(td, f"f_{i:03d}.svg"), "w", encoding="utf-8") as out:
                out.write(frame_svg)
        for i in range(anim_frames, anim_frames + hold_frames):
            with open(os.path.join(td, f"f_{i:03d}.svg"), "w", encoding="utf-8") as out:
                out.write(svg_text)
        cmd = [
            "ffmpeg", "-y", "-loglevel", "error",
            "-framerate", "24",
            "-i", os.path.join(td, "f_%03d.svg"),
            "-vcodec", "libwebp_anim",
            "-loop", "0",
            "-preset", "drawing",
            "-quality", "86",
            "-compression_level", "5",
            webp_path,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"ffmpeg failed on {svg_path}: {res.stderr}")


def main():
    docs_assets = os.path.join("docs", "assets")
    web_assets = os.path.join("website", "public", "assets")
    has_web = os.path.isdir(web_assets)
    total_bytes = 0
    count = 0

    for base, mode in CHARTS:
        for suffix in ("dark", "light"):
            svg_path = os.path.join(docs_assets, f"{base}_{suffix}.svg")
            if not os.path.exists(svg_path):
                continue
            webp_name = f"{base}_{suffix}.webp"
            webp_path = os.path.join(docs_assets, webp_name)
            render_animated_webp(svg_path, webp_path, mode)
            sz = os.path.getsize(webp_path)
            total_bytes += sz
            count += 1
            if has_web:
                shutil.copy2(webp_path, os.path.join(web_assets, webp_name))

    # Copy hero demo animated WebP from chart_line
    for suffix in ("dark", "light"):
        src = os.path.join(docs_assets, f"chart_line_{suffix}.webp")
        dst = os.path.join(docs_assets, f"demo_{suffix}.webp")
        shutil.copy2(src, dst)
        if has_web:
            shutil.copy2(dst, os.path.join(web_assets, f"demo_{suffix}.webp"))

    print(f"Rendered {count} staggered eased animated WebP charts ({total_bytes / 1024.0:.1f} KB total) + hero demo WebPs.")


if __name__ == "__main__":
    main()
