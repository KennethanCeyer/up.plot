#!/usr/bin/env python3
"""Fair, reproducible GCP n2-standard-8 benchmark harness for up.plot (-O3) vs
Rust plotters, Matplotlib, Seaborn, and Plotly + Kaleido.

Workloads (all verified for valid SVG / PNG output, 1 warmup + >=5 timed runs):
  1. line_100k_svg          : 100,000-point line chart -> SVG (820x460)
  2. scatter_25k_svg        : 25,000-point scatter plot -> SVG (820x460)
  3. bar_multi_svg          : 12-category x 4-series grouped bar -> SVG (820x460)
  4. heatmap_svg            : 20x20 matrix heatmap -> SVG (820x460)
  5. subplots_dashboard_svg : 2x2 executive dashboard (line+scatter+bar+heatmap) -> SVG (960x640)
  6. line_10k_png           : 10,000-point line chart -> PNG (820x460, IHDR verified)
  7. scatter_10k_png        : 10,000-point scatter plot -> PNG (820x460, IHDR verified)
  +  cold_start_ms          : Isolated fresh process spawn -> 1k line SVG -> exit (median of 5)
  +  peak_rss_mb            : Isolated child Peak RSS during full suite (Linux ru_maxrss)
"""
import argparse
import io
import json
import math
import os
import platform
import resource
import statistics
import struct
import subprocess
import sys
import time

REPEATS = max(5, int(os.environ.get("BENCH_RUNS", "5")))
WARMUP = 1

WORKLOAD_KEYS = [
    "line_100k_svg",
    "scatter_25k_svg",
    "bar_multi_svg",
    "heatmap_svg",
    "subplots_dashboard_svg",
    "line_10k_png",
    "scatter_10k_png",
]


def verify_svg(data, min_bytes=2000):
    if isinstance(data, bytes):
        text = data.decode("utf-8", errors="replace")
    else:
        text = data
    if len(text) < min_bytes:
        return False
    if "<svg" not in text or "</svg>" not in text:
        return False
    has_mark = any(
        tag in text
        for tag in ("<path", "<circle", "<rect", "<polygon", "<polyline", "<use", "<image")
    )
    return has_mark


def verify_png(data, exp_w=820, exp_h=460):
    if not isinstance(data, (bytes, bytearray)) or len(data) < 1000:
        return False
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return False
    if data[12:16] != b"IHDR":
        return False
    if b"IDAT" not in data or b"IEND" not in data:
        return False
    w, h = struct.unpack(">II", data[16:24])
    return abs(w - exp_w) <= 1 and abs(h - exp_h) <= 1


def build_datasets():
    import numpy as np

    # 1. 100,000-point line
    idx100k = np.arange(100_000, dtype=np.float64)
    lx = idx100k * 0.001
    ly = np.sin(lx) * 40.0 + np.cos(lx * 0.37) * 15.0 + 50.0

    # 2. 25,000-point scatter
    idx25k = np.arange(25_000, dtype=np.int64)
    sx = ((idx25k * 48271) % 10000).astype(np.float64) * 0.01
    sy = ((idx25k * 16807 + 137) % 10000).astype(np.float64) * 0.01

    # 3. 12-category x 4-series grouped bar
    bar_cats = [f"M{i+1:02d}" for i in range(12)]
    fi = np.arange(12, dtype=np.float64)
    bar_series = [
        45.0 + np.sin(fi * 0.5) * 18.0 + fi * 1.4,
        38.0 + np.cos(fi * 0.6) * 14.0 + fi * 1.1,
        31.0 + np.sin(fi * 0.8 + 1.0) * 12.0 + fi * 0.9,
        24.0 + np.cos(fi * 0.4 + 0.5) * 10.0 + fi * 0.7,
    ]

    # 4. 20x20 heatmap
    hm = np.zeros((20, 20), dtype=np.float64)
    for r in range(20):
        for c in range(20):
            hm[r, c] = math.sin((r * 20 + c) * 0.17) * math.cos((r - c) * 0.23)

    # 5. 2x2 dashboard datasets
    idx2k = np.arange(2000, dtype=np.int64)
    d_lx = idx2k.astype(np.float64) * 0.01
    d_ly = np.sin(d_lx) * 35.0 + 50.0
    d_sx = ((idx2k * 48271) % 10000).astype(np.float64) * 0.01
    d_sy = ((idx2k * 16807 + 137) % 10000).astype(np.float64) * 0.01
    d_cats = [f"Q{i+1}" for i in range(8)]
    d_b0 = np.array([42.0, 51.0, 48.0, 62.0, 59.0, 68.0, 74.0, 81.0])
    d_b1 = np.array([35.0, 41.0, 44.0, 52.0, 50.0, 57.0, 63.0, 69.0])
    d_hm = np.array(
        [[math.sin((r * 10 + c) * 0.21) for c in range(10)] for r in range(10)],
        dtype=np.float64,
    )

    # 6 & 7. 10,000-point PNG datasets
    idx10k = np.arange(10_000, dtype=np.int64)
    plx = idx10k.astype(np.float64) * 0.01
    ply = np.sin(plx) * 40.0 + np.cos(plx * 0.37) * 15.0 + 50.0
    psx = ((idx10k * 48271) % 10000).astype(np.float64) * 0.01
    psy = ((idx10k * 16807 + 137) % 10000).astype(np.float64) * 0.01

    return {
        "lx": lx,
        "ly": ly,
        "sx": sx,
        "sy": sy,
        "bar_cats": bar_cats,
        "bar_series": bar_series,
        "hm": hm,
        "d_lx": d_lx,
        "d_ly": d_ly,
        "d_sx": d_sx,
        "d_sy": d_sy,
        "d_cats": d_cats,
        "d_b0": d_b0,
        "d_b1": d_b1,
        "d_hm": d_hm,
        "plx": plx,
        "ply": ply,
        "psx": psx,
        "psy": psy,
    }


def time_workload(fn, validator, repeats=REPEATS, warmup=WARMUP):
    runs = []
    n_bytes = 0
    valid = True
    for it in range(warmup + repeats):
        t0 = time.perf_counter()
        out = fn()
        t1 = time.perf_counter()
        if it >= warmup:
            runs.append(round((t1 - t0) * 1000.0, 3))
            n_bytes = len(out.encode("utf-8") if isinstance(out, str) else out)
            if not validator(out):
                valid = False
    return {
        "median_ms": round(statistics.median(runs), 3),
        "min_ms": round(min(runs), 3),
        "max_ms": round(max(runs), 3),
        "bytes": n_bytes,
        "valid": valid,
        "runs_ms": runs,
    }


def worker_matplotlib(cold=False):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    if cold:
        xs = np.arange(1000, dtype=np.float64) * 0.05
        ys = np.sin(xs) * 40.0 + 50.0
        fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
        ax.set_title("Cold Start 1k")
        ax.plot(xs, ys)
        buf = io.StringIO()
        fig.savefig(buf, format="svg")
        svg = buf.getvalue()
        plt.close(fig)
        print(
            "WORKER_COLD="
            + json.dumps({"bytes": len(svg.encode("utf-8")), "valid": verify_svg(svg, 2000)})
        )
        return

    d = build_datasets()

    def w_line_100k():
        fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
        ax.set_title("Signal 100k")
        ax.plot(d["lx"], d["ly"])
        buf = io.StringIO()
        fig.savefig(buf, format="svg")
        plt.close(fig)
        return buf.getvalue()

    def w_scatter_25k():
        fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
        ax.set_title("Scatter 25k")
        ax.scatter(d["sx"], d["sy"], s=12, linewidths=0)
        buf = io.StringIO()
        fig.savefig(buf, format="svg")
        plt.close(fig)
        return buf.getvalue()

    def w_bar_multi():
        fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
        ax.set_title("Multi-Series Bar")
        x = np.arange(12)
        w = 0.2
        names = ["North", "South", "East", "West"]
        for i, vals in enumerate(d["bar_series"]):
            ax.bar(x + (i - 1.5) * w, vals, width=w, label=names[i])
        ax.set_xticks(x)
        ax.set_xticklabels(d["bar_cats"])
        ax.legend()
        buf = io.StringIO()
        fig.savefig(buf, format="svg")
        plt.close(fig)
        return buf.getvalue()

    def w_heatmap():
        fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
        ax.set_title("Matrix 20x20")
        im = ax.imshow(d["hm"], cmap="coolwarm", aspect="auto")
        fig.colorbar(im, ax=ax)
        buf = io.StringIO()
        fig.savefig(buf, format="svg")
        plt.close(fig)
        return buf.getvalue()

    def w_subplots():
        fig, axs = plt.subplots(2, 2, figsize=(9.6, 6.4), dpi=100)
        fig.suptitle("Executive Dashboard")
        axs[0, 0].set_title("Signal 2k")
        axs[0, 0].plot(d["d_lx"], d["d_ly"])
        axs[0, 1].set_title("Scatter 2k")
        axs[0, 1].scatter(d["d_sx"], d["d_sy"], s=10, linewidths=0)
        x = np.arange(8)
        axs[1, 0].set_title("Quarterly")
        axs[1, 0].bar(x - 0.18, d["d_b0"], width=0.35, label="Actual")
        axs[1, 0].bar(x + 0.18, d["d_b1"], width=0.35, label="Target")
        axs[1, 0].set_xticks(x)
        axs[1, 0].set_xticklabels(d["d_cats"])
        axs[1, 1].set_title("Correlation")
        axs[1, 1].imshow(d["d_hm"], cmap="coolwarm", aspect="auto")
        buf = io.StringIO()
        fig.savefig(buf, format="svg")
        plt.close(fig)
        return buf.getvalue()

    def w_line_10k_png():
        fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
        ax.set_title("Line 10k PNG")
        ax.plot(d["plx"], d["ply"])
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=100)
        plt.close(fig)
        return buf.getvalue()

    def w_scatter_10k_png():
        fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
        ax.set_title("Scatter 10k PNG")
        ax.scatter(d["psx"], d["psy"], s=12, linewidths=0)
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=100)
        plt.close(fig)
        return buf.getvalue()

    res = {
        "line_100k_svg": time_workload(w_line_100k, lambda s: verify_svg(s, 3000)),
        "scatter_25k_svg": time_workload(w_scatter_25k, lambda s: verify_svg(s, 10_000)),
        "bar_multi_svg": time_workload(w_bar_multi, lambda s: verify_svg(s, 3000)),
        "heatmap_svg": time_workload(w_heatmap, lambda s: verify_svg(s, 3000)),
        "subplots_dashboard_svg": time_workload(w_subplots, lambda s: verify_svg(s, 8000)),
        "line_10k_png": time_workload(w_line_10k_png, lambda b: verify_png(b, 820, 460)),
        "scatter_10k_png": time_workload(w_scatter_10k_png, lambda b: verify_png(b, 820, 460)),
    }
    res["valid"] = all(res[k]["valid"] for k in WORKLOAD_KEYS)
    print("WORKER_JSON=" + json.dumps(res))


def worker_seaborn(cold=False):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    import seaborn as sns

    sns.set_theme(style="whitegrid")

    if cold:
        xs = np.arange(1000, dtype=np.float64) * 0.05
        ys = np.sin(xs) * 40.0 + 50.0
        fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
        ax.set_title("Cold Start 1k")
        sns.lineplot(x=xs, y=ys, ax=ax, estimator=None, sort=False)
        buf = io.StringIO()
        fig.savefig(buf, format="svg")
        svg = buf.getvalue()
        plt.close(fig)
        print(
            "WORKER_COLD="
            + json.dumps({"bytes": len(svg.encode("utf-8")), "valid": verify_svg(svg, 2000)})
        )
        return

    d = build_datasets()
    # Pre-build tidy arrays for Seaborn multi-series barplot
    bar_x = d["bar_cats"] * 4
    bar_y = np.concatenate(d["bar_series"])
    bar_hue = (
        ["North"] * 12 + ["South"] * 12 + ["East"] * 12 + ["West"] * 12
    )
    d_bar_x = d["d_cats"] * 2
    d_bar_y = np.concatenate([d["d_b0"], d["d_b1"]])
    d_bar_hue = ["Actual"] * 8 + ["Target"] * 8

    def w_line_100k():
        fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
        ax.set_title("Signal 100k")
        sns.lineplot(x=d["lx"], y=d["ly"], ax=ax, estimator=None, sort=False)
        buf = io.StringIO()
        fig.savefig(buf, format="svg")
        plt.close(fig)
        return buf.getvalue()

    def w_scatter_25k():
        fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
        ax.set_title("Scatter 25k")
        sns.scatterplot(x=d["sx"], y=d["sy"], s=12, linewidth=0, ax=ax)
        buf = io.StringIO()
        fig.savefig(buf, format="svg")
        plt.close(fig)
        return buf.getvalue()

    def w_bar_multi():
        fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
        ax.set_title("Multi-Series Bar")
        sns.barplot(x=bar_x, y=bar_y, hue=bar_hue, errorbar=None, ax=ax)
        buf = io.StringIO()
        fig.savefig(buf, format="svg")
        plt.close(fig)
        return buf.getvalue()

    def w_heatmap():
        fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
        ax.set_title("Matrix 20x20")
        sns.heatmap(d["hm"], cmap="coolwarm", ax=ax)
        buf = io.StringIO()
        fig.savefig(buf, format="svg")
        plt.close(fig)
        return buf.getvalue()

    def w_subplots():
        fig, axs = plt.subplots(2, 2, figsize=(9.6, 6.4), dpi=100)
        fig.suptitle("Executive Dashboard")
        axs[0, 0].set_title("Signal 2k")
        sns.lineplot(x=d["d_lx"], y=d["d_ly"], ax=axs[0, 0], estimator=None, sort=False)
        axs[0, 1].set_title("Scatter 2k")
        sns.scatterplot(x=d["d_sx"], y=d["d_sy"], s=10, linewidth=0, ax=axs[0, 1])
        axs[1, 0].set_title("Quarterly")
        sns.barplot(x=d_bar_x, y=d_bar_y, hue=d_bar_hue, errorbar=None, ax=axs[1, 0])
        axs[1, 1].set_title("Correlation")
        sns.heatmap(d["d_hm"], cmap="coolwarm", cbar=False, ax=axs[1, 1])
        buf = io.StringIO()
        fig.savefig(buf, format="svg")
        plt.close(fig)
        return buf.getvalue()

    def w_line_10k_png():
        fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
        ax.set_title("Line 10k PNG")
        sns.lineplot(x=d["plx"], y=d["ply"], ax=ax, estimator=None, sort=False)
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=100)
        plt.close(fig)
        return buf.getvalue()

    def w_scatter_10k_png():
        fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
        ax.set_title("Scatter 10k PNG")
        sns.scatterplot(x=d["psx"], y=d["psy"], s=12, linewidth=0, ax=ax)
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=100)
        plt.close(fig)
        return buf.getvalue()

    res = {
        "line_100k_svg": time_workload(w_line_100k, lambda s: verify_svg(s, 3000)),
        "scatter_25k_svg": time_workload(w_scatter_25k, lambda s: verify_svg(s, 10_000)),
        "bar_multi_svg": time_workload(w_bar_multi, lambda s: verify_svg(s, 3000)),
        "heatmap_svg": time_workload(w_heatmap, lambda s: verify_svg(s, 3000)),
        "subplots_dashboard_svg": time_workload(w_subplots, lambda s: verify_svg(s, 8000)),
        "line_10k_png": time_workload(w_line_10k_png, lambda b: verify_png(b, 820, 460)),
        "scatter_10k_png": time_workload(w_scatter_10k_png, lambda b: verify_png(b, 820, 460)),
    }
    res["valid"] = all(res[k]["valid"] for k in WORKLOAD_KEYS)
    print("WORKER_JSON=" + json.dumps(res))


def worker_plotly_kaleido(cold=False):
    import numpy as np
    import plotly.graph_objects as go
    from plotly.subplots import make_subplots

    if cold:
        xs = np.arange(1000, dtype=np.float64) * 0.05
        ys = np.sin(xs) * 40.0 + 50.0
        fig = go.Figure(go.Scatter(x=xs, y=ys, mode="lines"))
        fig.update_layout(title="Cold Start 1k", width=820, height=460)
        svg_bytes = fig.to_image(format="svg", width=820, height=460)
        print(
            "WORKER_COLD="
            + json.dumps({"bytes": len(svg_bytes), "valid": verify_svg(svg_bytes, 2000)})
        )
        return

    d = build_datasets()

    def w_line_100k():
        fig = go.Figure(go.Scatter(x=d["lx"], y=d["ly"], mode="lines", name="Signal"))
        fig.update_layout(title="Signal 100k", width=820, height=460)
        return fig.to_image(format="svg", width=820, height=460)

    def w_scatter_25k():
        fig = go.Figure(
            go.Scatter(x=d["sx"], y=d["sy"], mode="markers", marker=dict(size=4), name="Points")
        )
        fig.update_layout(title="Scatter 25k", width=820, height=460)
        return fig.to_image(format="svg", width=820, height=460)

    def w_bar_multi():
        names = ["North", "South", "East", "West"]
        fig = go.Figure(
            data=[
                go.Bar(name=names[i], x=d["bar_cats"], y=d["bar_series"][i])
                for i in range(4)
            ]
        )
        fig.update_layout(title="Multi-Series Bar", barmode="group", width=820, height=460)
        return fig.to_image(format="svg", width=820, height=460)

    def w_heatmap():
        fig = go.Figure(go.Heatmap(z=d["hm"], colorscale="RdBu"))
        fig.update_layout(title="Matrix 20x20", width=820, height=460)
        return fig.to_image(format="svg", width=820, height=460)

    def w_subplots():
        fig = make_subplots(
            rows=2,
            cols=2,
            subplot_titles=("Signal 2k", "Scatter 2k", "Quarterly", "Correlation"),
        )
        fig.add_trace(go.Scatter(x=d["d_lx"], y=d["d_ly"], mode="lines", name="Wave"), row=1, col=1)
        fig.add_trace(
            go.Scatter(x=d["d_sx"], y=d["d_sy"], mode="markers", marker=dict(size=3), name="Cloud"),
            row=1,
            col=2,
        )
        fig.add_trace(go.Bar(x=d["d_cats"], y=d["d_b0"], name="Actual"), row=2, col=1)
        fig.add_trace(go.Bar(x=d["d_cats"], y=d["d_b1"], name="Target"), row=2, col=1)
        fig.add_trace(go.Heatmap(z=d["d_hm"], showscale=False), row=2, col=2)
        fig.update_layout(title="Executive Dashboard", width=960, height=640)
        return fig.to_image(format="svg", width=960, height=640)

    def w_line_10k_png():
        fig = go.Figure(go.Scatter(x=d["plx"], y=d["ply"], mode="lines", name="Signal"))
        fig.update_layout(title="Line 10k PNG", width=820, height=460)
        return fig.to_image(format="png", width=820, height=460, scale=1)

    def w_scatter_10k_png():
        fig = go.Figure(
            go.Scatter(x=d["psx"], y=d["psy"], mode="markers", marker=dict(size=4), name="Points")
        )
        fig.update_layout(title="Scatter 10k PNG", width=820, height=460)
        return fig.to_image(format="png", width=820, height=460, scale=1)

    res = {
        "line_100k_svg": time_workload(w_line_100k, lambda s: verify_svg(s, 3000)),
        "scatter_25k_svg": time_workload(w_scatter_25k, lambda s: verify_svg(s, 10_000)),
        "bar_multi_svg": time_workload(w_bar_multi, lambda s: verify_svg(s, 3000)),
        "heatmap_svg": time_workload(w_heatmap, lambda s: verify_svg(s, 3000)),
        "subplots_dashboard_svg": time_workload(w_subplots, lambda s: verify_svg(s, 8000)),
        "line_10k_png": time_workload(w_line_10k_png, lambda b: verify_png(b, 820, 460)),
        "scatter_10k_png": time_workload(w_scatter_10k_png, lambda b: verify_png(b, 820, 460)),
    }
    res["valid"] = all(res[k]["valid"] for k in WORKLOAD_KEYS)
    print("WORKER_JSON=" + json.dumps(res))


def measure_isolated(cmd):
    """Run cmd in a dedicated child monitor to capture accurate Linux Peak RSS and wall time."""
    wrapper = [
        sys.executable,
        "-c",
        (
            "import json, resource, subprocess, sys, time\n"
            "t0 = time.perf_counter()\n"
            "p = subprocess.run(sys.argv[1:], capture_output=True, text=True)\n"
            "t1 = time.perf_counter()\n"
            "rss_kb = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss\n"
            "if p.returncode != 0:\n"
            "    sys.stderr.write(p.stderr)\n"
            "    sys.stderr.write(p.stdout)\n"
            "    sys.exit(p.returncode)\n"
            "print(json.dumps({'wall_ms': round((t1 - t0) * 1000.0, 3), "
            "'rss_mb': round(rss_kb / 1024.0, 2), 'stdout': p.stdout}))\n"
        ),
        *cmd,
    ]
    raw = subprocess.check_output(wrapper, text=True)
    return json.loads(raw)


def parse_prefixed_json(stdout, prefix):
    for line in stdout.splitlines():
        if line.startswith(prefix):
            return json.loads(line.split("=", 1)[1])
    raise RuntimeError(f"Expected prefix {prefix} not found in output:\n{stdout[:800]}")


def measure_cold_start(cmd, prefix, repeats=REPEATS):
    # 1 warmup process spawn + `repeats` timed isolated spawns
    _ = measure_isolated(cmd)
    walls = []
    valid = True
    n_bytes = 0
    for _ in range(repeats):
        r = measure_isolated(cmd)
        payload = parse_prefixed_json(r["stdout"], prefix)
        walls.append(r["wall_ms"])
        n_bytes = payload["bytes"]
        if not payload.get("valid", False):
            valid = False
    return {
        "median_ms": round(statistics.median(walls), 3),
        "min_ms": round(min(walls), 3),
        "max_ms": round(max(walls), 3),
        "bytes": n_bytes,
        "valid": valid,
        "runs_ms": walls,
    }


def read_cpu_model():
    try:
        with open("/proc/cpuinfo", encoding="utf-8") as f:
            for line in f:
                if line.startswith("model name"):
                    return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def cmd_version(cmd):
    try:
        out = subprocess.check_output(cmd, text=True, stderr=subprocess.STDOUT).strip()
        return out.splitlines()[0] if out else "unknown"
    except Exception:
        return "unknown"


def collect_env_metadata():
    env_path = os.environ.get("BENCH_ENV_JSON", "")
    if env_path and os.path.isfile(env_path):
        with open(env_path, encoding="utf-8") as f:
            env_doc = json.load(f)
    else:
        env_doc = {
            "machineType": os.environ.get("BENCH_MACHINE_TYPE", "local"),
            "cpuPlatform": "unknown",
            "zone": "local",
            "cpu": read_cpu_model(),
            "vcpus": os.cpu_count() or 1,
            "memoryGb": 0.0,
            "kernel": platform.release(),
            "os": platform.platform(),
            "upVersion": cmd_version([os.environ.get("UP_BIN", "up"), "version"]),
            "upCommit": "local",
            "runId": os.environ.get("BENCH_RUN_ID", ""),
            "runUrl": os.environ.get("BENCH_RUN_URL", ""),
            "timestampUtc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "methodology": "Warmup + median of >=5 runs with valid SVG/PNG output verification.",
        }

    versions = {
        "up": cmd_version([os.environ.get("UP_BIN", "up"), "version"]),
        "python": platform.python_version(),
        "rustc": cmd_version(["rustc", "--version"]),
        "plotters": "0.3.7",
    }
    for pkg in ("numpy", "matplotlib", "seaborn", "plotly", "kaleido"):
        try:
            mod = __import__(pkg)
            versions[pkg] = getattr(mod, "__version__", "installed")
        except Exception:
            versions[pkg] = "unavailable"
    env_doc["versions"] = versions
    env_doc["repeats"] = REPEATS
    env_doc["warmup"] = WARMUP
    return env_doc


def run_all():
    env_meta = collect_env_metadata()
    up_bin = os.environ.get("UPPLOT_BENCH_BIN", "/tmp/bench_upplot_bin")
    rust_bin = os.environ.get(
        "PLOTTERS_BENCH_BIN",
        os.path.join("benchmarks", "rust_plotters", "target", "release", "bench_plotters"),
    )
    script_path = os.path.abspath(__file__)

    engine_specs = [
        ("up.plot", "up.plot (-O3)", [up_bin], [up_bin, "--cold"], "UPPLOT_JSON=", "UPPLOT_COLD="),
        (
            "rust_plotters",
            "Rust plotters (--release)",
            [rust_bin],
            [rust_bin, "--cold"],
            "PLOTTERS_JSON=",
            "PLOTTERS_COLD=",
        ),
        (
            "matplotlib",
            "Matplotlib (Agg/SVG)",
            [sys.executable, script_path, "--worker", "matplotlib"],
            [sys.executable, script_path, "--worker", "matplotlib", "--cold"],
            "WORKER_JSON=",
            "WORKER_COLD=",
        ),
        (
            "seaborn",
            "Seaborn (Matplotlib)",
            [sys.executable, script_path, "--worker", "seaborn"],
            [sys.executable, script_path, "--worker", "seaborn", "--cold"],
            "WORKER_JSON=",
            "WORKER_COLD=",
        ),
        (
            "plotly_kaleido",
            "Plotly + Kaleido",
            [sys.executable, script_path, "--worker", "plotly_kaleido"],
            [sys.executable, script_path, "--worker", "plotly_kaleido", "--cold"],
            "WORKER_JSON=",
            "WORKER_COLD=",
        ),
    ]

    engines = {}
    for key, label, suite_cmd, cold_cmd, suite_prefix, cold_prefix in engine_specs:
        print(f"==> Benchmarking {label} (warmup={WARMUP}, repeats={REPEATS})...", flush=True)
        suite_run = measure_isolated(suite_cmd)
        suite_data = parse_prefixed_json(suite_run["stdout"], suite_prefix)
        cold_data = measure_cold_start(cold_cmd, cold_prefix, repeats=REPEATS)

        engine_entry = {
            "label": label,
            "workloads": {k: suite_data[k] for k in WORKLOAD_KEYS},
            "cold_start": cold_data,
            "peak_rss_mb": suite_run["rss_mb"],
            "suite_wall_ms": suite_run["wall_ms"],
            "valid": bool(suite_data.get("valid", False) and cold_data.get("valid", False)),
        }
        engines[key] = engine_entry
        print(
            f"    done: line100k={engine_entry['workloads']['line_100k_svg']['median_ms']:.2f}ms, "
            f"scat25k={engine_entry['workloads']['scatter_25k_svg']['median_ms']:.2f}ms, "
            f"dash={engine_entry['workloads']['subplots_dashboard_svg']['median_ms']:.2f}ms, "
            f"line10kPNG={engine_entry['workloads']['line_10k_png']['median_ms']:.2f}ms, "
            f"cold={cold_data['median_ms']:.2f}ms, rss={suite_run['rss_mb']:.1f}MB, valid={engine_entry['valid']}",
            flush=True,
        )

    results = {
        "schemaVersion": 2,
        "package": "up.plot",
        "environment": env_meta,
        "workloads": [
            {"id": "line_100k_svg", "title": "100k-Point Line (SVG)", "unit": "ms", "canvas": "820x460"},
            {"id": "scatter_25k_svg", "title": "25k-Point Scatter (SVG)", "unit": "ms", "canvas": "820x460"},
            {"id": "bar_multi_svg", "title": "Multi-Series Bar 12x4 (SVG)", "unit": "ms", "canvas": "820x460"},
            {"id": "heatmap_svg", "title": "20x20 Matrix Heatmap (SVG)", "unit": "ms", "canvas": "820x460"},
            {"id": "subplots_dashboard_svg", "title": "2x2 Dashboard Subplots (SVG)", "unit": "ms", "canvas": "960x640"},
            {"id": "line_10k_png", "title": "10k-Point Line (PNG)", "unit": "ms", "canvas": "820x460"},
            {"id": "scatter_10k_png", "title": "10k-Point Scatter (PNG)", "unit": "ms", "canvas": "820x460"},
        ],
        "engines": engines,
        "all_valid": all(e["valid"] for e in engines.values()),
    }

    out_path = os.environ.get("BENCH_OUT_JSON", os.path.join("benchmarks", "results.json"))
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print("\n=== Benchmark Summary (Median of " + str(REPEATS) + " runs, lower is better) ===", flush=True)
    header = f"{'Engine':<26} {'Line100k':>9} {'Scat25k':>9} {'Bar12x4':>8} {'Heat20':>8} {'Dash2x2':>9} {'LinePNG':>9} {'ScatPNG':>9} {'Cold':>9} {'RSS(MB)':>8} {'OK':>4}"
    print(header, flush=True)
    print("-" * len(header), flush=True)
    for k, e in engines.items():
        w = e["workloads"]
        print(
            f"{e['label']:<26} "
            f"{w['line_100k_svg']['median_ms']:>8.2f} "
            f"{w['scatter_25k_svg']['median_ms']:>8.2f} "
            f"{w['bar_multi_svg']['median_ms']:>8.2f} "
            f"{w['heatmap_svg']['median_ms']:>8.2f} "
            f"{w['subplots_dashboard_svg']['median_ms']:>8.2f} "
            f"{w['line_10k_png']['median_ms']:>8.2f} "
            f"{w['scatter_10k_png']['median_ms']:>8.2f} "
            f"{e['cold_start']['median_ms']:>8.2f} "
            f"{e['peak_rss_mb']:>8.1f} "
            f"{'PASS' if e['valid'] else 'FAIL':>4}",
            flush=True,
        )

    if not results["all_valid"]:
        for ek, ev in engines.items():
            if not ev["valid"]:
                bad = [wk for wk, wv in ev["workloads"].items() if not wv["valid"]]
                if not ev["cold_start"]["valid"]:
                    bad.append("cold_start")
                print(f"VALIDATION FAILED for {ek}: {bad}", file=sys.stderr)
        print("ERROR: One or more engines failed output verification!", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", choices=["matplotlib", "seaborn", "plotly_kaleido"])
    parser.add_argument("--cold", action="store_true")
    args = parser.parse_args()

    if args.worker == "matplotlib":
        worker_matplotlib(cold=args.cold)
    elif args.worker == "seaborn":
        worker_seaborn(cold=args.cold)
    elif args.worker == "plotly_kaleido":
        worker_plotly_kaleido(cold=args.cold)
    else:
        run_all()


if __name__ == "__main__":
    main()
