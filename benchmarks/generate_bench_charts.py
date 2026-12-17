#!/usr/bin/env python3
"""Generate wrapup v0.2.4 Light/Dark benchmark SVGs from benchmarks/results.json."""
import html
import json
import os
import shutil
import sys

THEMES = {
    "dark": {
        "bg": "#000000",
        "panel": "#0c0c0e",
        "border": "#262626",
        "fg": "#ffffff",
        "muted": "#a1a1aa",
        "track": "#18181b",
        "up_bar": "#60a5fa",
        "up_badge_bg": "#0c192d",
        "up_badge_fg": "#93c5fd",
        "rust_bar": "#34d399",
        "peer_bar": "#52525b",
    },
    "light": {
        "bg": "#ffffff",
        "panel": "#fafafa",
        "border": "#eaeaea",
        "fg": "#101216",
        "muted": "#52525b",
        "track": "#f4f4f5",
        "up_bar": "#2563eb",
        "up_badge_bg": "#eff6ff",
        "up_badge_fg": "#1d4ed8",
        "rust_bar": "#059669",
        "peer_bar": "#a1a1aa",
    },
}

ENGINE_ORDER = [
    ("up.plot", "up.plot (-O3)"),
    ("rust_plotters", "Rust plotters"),
    ("matplotlib", "Matplotlib"),
    ("seaborn", "Seaborn"),
    ("plotly_kaleido", "Plotly + Kaleido"),
]

FONT_SANS = "'Gilroy', 'Pretendard', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
FONT_MONO = "'Roboto Mono', ui-monospace, SFMono-Regular, Menlo, monospace"


def fmt_val(v, unit):
    if unit == "MB":
        return f"{v:.1f} MB"
    if v < 10.0:
        return f"{v:.2f} ms"
    if v < 100.0:
        return f"{v:.1f} ms"
    return f"{v:,.0f} ms"


def render_quad_svg(title, subtitle, panels, theme_name):
    th = THEMES[theme_name]
    W, H = 960, 560
    pad = 22
    header_h = 74
    gap = 16
    card_w = (W - pad * 2 - gap) / 2.0
    card_h = (H - header_h - pad - gap - 26) / 2.0

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{html.escape(title)}">',
        f'<rect width="{W}" height="{H}" rx="12" fill="{th["bg"]}" stroke="{th["border"]}" stroke-width="1" />',
        f'<text x="{pad}" y="34" fill="{th["fg"]}" font-family="{FONT_SANS}" font-size="17" font-weight="600" letter-spacing="-0.02em">{html.escape(title)}</text>',
        f'<text x="{pad}" y="54" fill="{th["muted"]}" font-family="{FONT_MONO}" font-size="11">{html.escape(subtitle)}</text>',
    ]

    for idx, panel in enumerate(panels):
        r = idx // 2
        c = idx % 2
        px = pad + c * (card_w + gap)
        py = header_h + r * (card_h + gap)

        parts.append(
            f'<rect x="{px:.1f}" y="{py:.1f}" width="{card_w:.1f}" height="{card_h:.1f}" rx="10" fill="{th["panel"]}" stroke="{th["border"]}" stroke-width="1" />'
        )
        parts.append(
            f'<text x="{px + 16:.1f}" y="{py + 26:.1f}" fill="{th["fg"]}" font-family="{FONT_SANS}" font-size="13.5" font-weight="600">{html.escape(panel["title"])}</text>'
        )
        parts.append(
            f'<text x="{px + card_w - 16:.1f}" y="{py + 25:.1f}" text-anchor="end" fill="{th["muted"]}" font-family="{FONT_MONO}" font-size="10">{html.escape(panel["note"])}</text>'
        )

        rows = panel["rows"]
        max_v = max((row["value"] for row in rows), default=1.0)
        if max_v <= 0.0:
            max_v = 1.0

        label_w = 122.0
        val_w = 88.0
        bar_x = px + 16.0 + label_w
        bar_max_w = card_w - 32.0 - label_w - val_w
        start_y = py + 48.0
        row_h = (card_h - 60.0) / max(1, len(rows))

        for ri, row in enumerate(rows):
            ry = start_y + ri * row_h
            bh = min(18.0, row_h * 0.56)
            by = ry + (row_h - bh) * 0.5
            cy = by + bh * 0.5 + 3.5

            is_up = row["key"] == "up.plot"
            is_rust = row["key"] == "rust_plotters"
            bar_col = th["up_bar"] if is_up else (th["rust_bar"] if is_rust else th["peer_bar"])
            lbl_col = th["fg"] if is_up else th["muted"]
            lbl_wt = "600" if is_up else "400"

            parts.append(
                f'<text x="{bar_x - 10:.1f}" y="{cy:.1f}" text-anchor="end" fill="{lbl_col}" font-family="{FONT_MONO}" font-size="10.5" font-weight="{lbl_wt}">{html.escape(row["label"])}</text>'
            )
            parts.append(
                f'<rect x="{bar_x:.1f}" y="{by:.1f}" width="{bar_max_w:.1f}" height="{bh:.1f}" rx="4" fill="{th["track"]}" />'
            )
            bw = max(4.0, (row["value"] / max_v) * bar_max_w)
            parts.append(
                f'<rect x="{bar_x:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="4" fill="{bar_col}" />'
            )
            val_txt = fmt_val(row["value"], panel["unit"])
            parts.append(
                f'<text x="{bar_x + bar_max_w + 8:.1f}" y="{cy:.1f}" fill="{lbl_col}" font-family="{FONT_MONO}" font-size="10.5" font-weight="{lbl_wt}">{html.escape(val_txt)}</text>'
            )

    # Legend / footer
    fy = H - 12
    parts.append(
        f'<rect x="{pad}" y="{fy - 9}" width="9" height="9" rx="2.5" fill="{th["up_bar"]}" />'
        f'<text x="{pad + 14}" y="{fy}" fill="{th["muted"]}" font-family="{FONT_MONO}" font-size="10">up.plot (-O3)</text>'
        f'<rect x="{pad + 114}" y="{fy - 9}" width="9" height="9" rx="2.5" fill="{th["rust_bar"]}" />'
        f'<text x="{pad + 128}" y="{fy}" fill="{th["muted"]}" font-family="{FONT_MONO}" font-size="10">Rust plotters (--release)</text>'
        f'<rect x="{pad + 298}" y="{fy - 9}" width="9" height="9" rx="2.5" fill="{th["peer_bar"]}" />'
        f'<text x="{pad + 312}" y="{fy}" fill="{th["muted"]}" font-family="{FONT_MONO}" font-size="10">Python peers (Matplotlib, Seaborn, Plotly+Kaleido)</text>'
        f'<text x="{W - pad}" y="{fy}" text-anchor="end" fill="{th["muted"]}" font-family="{FONT_MONO}" font-size="10">Linear scale · Lower is better</text>'
    )
    parts.append("</svg>\n")
    return "\n".join(parts)


def main():
    res_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join("benchmarks", "results.json")
    with open(res_path, encoding="utf-8") as f:
        data = json.load(f)

    env = data.get("environment", {})
    engines = data.get("engines", {})
    mt = env.get("machineType", "n2-standard-8")
    cp = env.get("cpuPlatform", "Intel Ice Lake")
    vcpus = env.get("vcpus", 8)
    reps = env.get("repeats", 5)
    subtitle = f"GCP {mt} ({cp}, {vcpus} vCPU) · Warmup + median of {reps} runs · Output verified"

    def rows_for_workload(wk):
        out = []
        for key, lbl in ENGINE_ORDER:
            if key in engines and wk in engines[key]["workloads"]:
                out.append(
                    {
                        "key": key,
                        "label": lbl,
                        "value": float(engines[key]["workloads"][wk]["median_ms"]),
                    }
                )
        return out

    def rows_for_cold():
        return [
            {
                "key": key,
                "label": lbl,
                "value": float(engines[key]["cold_start"]["median_ms"]),
            }
            for key, lbl in ENGINE_ORDER
            if key in engines
        ]

    def rows_for_rss():
        return [
            {
                "key": key,
                "label": lbl,
                "value": float(engines[key]["peak_rss_mb"]),
            }
            for key, lbl in ENGINE_ORDER
            if key in engines
        ]

    svg_panels = [
        {"title": "100k-Point Line (SVG)", "note": "820x460", "unit": "ms", "rows": rows_for_workload("line_100k_svg")},
        {"title": "25k-Point Scatter (SVG)", "note": "820x460", "unit": "ms", "rows": rows_for_workload("scatter_25k_svg")},
        {"title": "20x20 Matrix Heatmap (SVG)", "note": "820x460", "unit": "ms", "rows": rows_for_workload("heatmap_svg")},
        {"title": "2x2 Dashboard Subplots (SVG)", "note": "960x640", "unit": "ms", "rows": rows_for_workload("subplots_dashboard_svg")},
    ]

    png_rss_panels = [
        {"title": "10k-Point Line (PNG)", "note": "820x460 RGBA/RGB", "unit": "ms", "rows": rows_for_workload("line_10k_png")},
        {"title": "10k-Point Scatter (PNG)", "note": "820x460 RGBA/RGB", "unit": "ms", "rows": rows_for_workload("scatter_10k_png")},
        {"title": "Cold Start Wall Time", "note": "spawn -> 1k SVG", "unit": "ms", "rows": rows_for_cold()},
        {"title": "Peak Process RSS", "note": "isolated suite", "unit": "MB", "rows": rows_for_rss()},
    ]

    os.makedirs("docs/assets", exist_ok=True)
    web_assets = os.path.join("website", "public", "assets")
    has_web = os.path.isdir(web_assets)

    generated = []
    for theme_name in ("dark", "light"):
        s1 = render_quad_svg(
            "up.plot vs Peer Libraries — Vector SVG Rendering",
            subtitle,
            svg_panels,
            theme_name,
        )
        p1 = os.path.join("docs", "assets", f"bench_svg_{theme_name}.svg")
        with open(p1, "w", encoding="utf-8") as f:
            f.write(s1)
        generated.append(p1)

        s2 = render_quad_svg(
            "up.plot vs Peer Libraries — PNG Export, Cold Start & Peak RSS",
            subtitle,
            png_rss_panels,
            theme_name,
        )
        p2 = os.path.join("docs", "assets", f"bench_png_rss_{theme_name}.svg")
        with open(p2, "w", encoding="utf-8") as f:
            f.write(s2)
        generated.append(p2)

        if has_web:
            shutil.copy2(p1, os.path.join(web_assets, os.path.basename(p1)))
            shutil.copy2(p2, os.path.join(web_assets, os.path.basename(p2)))

    print("Generated benchmark SVGs:", ", ".join(generated))


if __name__ == "__main__":
    main()
