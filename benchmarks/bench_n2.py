#!/usr/bin/env python3
"""GCP n2-standard-8 median-of-5 benchmark for up.plot vs Matplotlib and Plotly."""
import io
import json
import math
import os
import platform
import statistics
import subprocess
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import plotly.graph_objects as go

REPEATS = 5


def run_matplotlib():
    xs = [i * 0.05 for i in range(1000)]
    ys = [math.sin(x) * 40.0 + 50.0 + (i % 7) * 0.3 for i, x in enumerate(xs)]

    t0 = time.perf_counter()
    fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
    ax.fill_between(xs, ys, alpha=0.15)
    ax.plot(xs, ys)
    buf = io.StringIO()
    fig.savefig(buf, format="svg")
    s_line = buf.getvalue()
    plt.close(fig)
    t1 = time.perf_counter()

    sx = [((i * 37) % 1000) * 0.1 for i in range(5000)]
    sy = [((i * 73) % 1000) * 0.1 for i in range(5000)]
    t2 = time.perf_counter()
    fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
    ax.scatter(sx, sy, s=12)
    buf = io.StringIO()
    fig.savefig(buf, format="svg")
    s_scat = buf.getvalue()
    plt.close(fig)
    t3 = time.perf_counter()

    mat = np.array([math.sin(i * 0.21) for i in range(100)]).reshape(10, 10)
    t4 = time.perf_counter()
    fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
    ax.imshow(mat)
    buf = io.StringIO()
    fig.savefig(buf, format="svg")
    s_heat = buf.getvalue()
    plt.close(fig)
    t5 = time.perf_counter()

    t6 = time.perf_counter()
    fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
    for i in range(200):
        base = 100.0 + (i % 25) * 0.8
        op = base
        cl = base + ((i % 5) - 2) * 0.9
        hi = max(op, cl) + 1.4
        lo = min(op, cl) - 1.4
        col = "#5da689" if cl >= op else "#c9756b"
        ax.plot([i, i], [lo, hi], color=col, linewidth=1.2)
        ax.bar(i, abs(cl - op) or 0.2, bottom=min(op, cl), width=0.55, color=col)
    buf = io.StringIO()
    fig.savefig(buf, format="svg")
    s_candle = buf.getvalue()
    plt.close(fig)
    t7 = time.perf_counter()

    t8 = time.perf_counter()
    fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=100)
    ax.fill_between(xs, ys, alpha=0.15)
    ax.plot(xs, ys)
    pbuf = io.BytesIO()
    fig.savefig(pbuf, format="png")
    png_len = len(pbuf.getvalue())
    plt.close(fig)
    t9 = time.perf_counter()

    valid = len(s_line) > 1000 and len(s_scat) > 5000 and len(s_heat) > 1000 and len(s_candle) > 1000 and png_len > 500
    return {
        "line_svg_ms": round((t1 - t0) * 1000, 2),
        "scatter_svg_ms": round((t3 - t2) * 1000, 2),
        "heatmap_svg_ms": round((t5 - t4) * 1000, 2),
        "candle_svg_ms": round((t7 - t6) * 1000, 2),
        "png_ms": round((t9 - t8) * 1000, 2),
        "valid": valid,
    }


def run_plotly():
    xs = [i * 0.05 for i in range(1000)]
    ys = [math.sin(x) * 40.0 + 50.0 + (i % 7) * 0.3 for i, x in enumerate(xs)]

    t0 = time.perf_counter()
    fig = go.Figure(go.Scatter(x=xs, y=ys, fill="tozeroy"))
    h_line = fig.to_html(include_plotlyjs=False)
    t1 = time.perf_counter()

    sx = [((i * 37) % 1000) * 0.1 for i in range(5000)]
    sy = [((i * 73) % 1000) * 0.1 for i in range(5000)]
    t2 = time.perf_counter()
    fig = go.Figure(go.Scatter(x=sx, y=sy, mode="markers"))
    h_scat = fig.to_html(include_plotlyjs=False)
    t3 = time.perf_counter()

    mat = [[math.sin((r * 10 + c) * 0.21) for c in range(10)] for r in range(10)]
    t4 = time.perf_counter()
    fig = go.Figure(go.Heatmap(z=mat))
    h_heat = fig.to_html(include_plotlyjs=False)
    t5 = time.perf_counter()

    op, hi, lo, cl = [], [], [], []
    for i in range(200):
        base = 100.0 + (i % 25) * 0.8
        o = base
        c = base + ((i % 5) - 2) * 0.9
        op.append(o)
        cl.append(c)
        hi.append(max(o, c) + 1.4)
        lo.append(min(o, c) - 1.4)
    t6 = time.perf_counter()
    fig = go.Figure(go.Candlestick(open=op, high=hi, low=lo, close=cl))
    h_candle = fig.to_html(include_plotlyjs=False)
    t7 = time.perf_counter()

    valid = len(h_line) > 500 and len(h_scat) > 500 and len(h_heat) > 500 and len(h_candle) > 500
    return {
        "line_svg_ms": round((t1 - t0) * 1000, 2),
        "scatter_svg_ms": round((t3 - t2) * 1000, 2),
        "heatmap_svg_ms": round((t5 - t4) * 1000, 2),
        "candle_svg_ms": round((t7 - t6) * 1000, 2),
        "png_ms": 0.0,
        "valid": valid,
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


def measure_isolated(cmd):
    wrapper = [
        sys.executable,
        "-c",
        (
            "import resource, subprocess, sys, time, json\n"
            "t0 = time.perf_counter()\n"
            "p = subprocess.run(sys.argv[1:], capture_output=True, text=True, check=True)\n"
            "t1 = time.perf_counter()\n"
            "rss_kb = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss\n"
            "print(json.dumps({'wall_ms': round((t1-t0)*1000, 2), 'rss_mb': round(rss_kb/1024.0, 2), 'stdout': p.stdout}))\n"
        ),
        *cmd,
    ]
    return json.loads(subprocess.check_output(wrapper, text=True))


def median_metrics(runs):
    metrics = ["line_svg_ms", "scatter_svg_ms", "heatmap_svg_ms", "candle_svg_ms", "png_ms"]
    out = {m: round(statistics.median(r[m] for r in runs), 2) for m in metrics}
    out["valid"] = all(r["valid"] for r in runs)
    return out


def main():
    up_bin = "/tmp/bench_upplot_bin"
    up_runs, up_rss, up_cold = [], [], []
    for _ in range(REPEATS):
        r = measure_isolated([up_bin])
        up_rss.append(r["rss_mb"])
        up_cold.append(r["wall_ms"])
        for line in r["stdout"].splitlines():
            if line.startswith("UPPLOT_JSON="):
                up_runs.append(json.loads(line.split("=", 1)[1]))

    results = {
        "hardware": {
            "machine_type": os.environ.get("BENCH_MACHINE_TYPE", "n2-standard-8"),
            "cpu_model": read_cpu_model(),
            "cpu_count": os.cpu_count(),
            "os": platform.platform(),
            "repeats": REPEATS,
            "versions": {
                "matplotlib": matplotlib.__version__,
                "plotly": __import__("plotly").__version__,
            },
        },
        "engines": {
            "up.plot": {
                **median_metrics(up_runs),
                "cold_total_ms": round(statistics.median(up_cold), 2),
                "peak_rss_mb": round(statistics.median(up_rss), 2),
            }
        },
    }

    py_engines = {
        "matplotlib": "import sys, json; sys.path.insert(0, 'benchmarks'); import bench_n2 as b; print(json.dumps(b.run_matplotlib()))",
        "plotly": "import sys, json; sys.path.insert(0, 'benchmarks'); import bench_n2 as b; print(json.dumps(b.run_plotly()))",
    }
    for name, code in py_engines.items():
        runs, rss_list, cold_list = [], [], []
        for _ in range(REPEATS):
            r = measure_isolated([sys.executable, "-c", code])
            rss_list.append(r["rss_mb"])
            cold_list.append(r["wall_ms"])
            runs.append(json.loads(r["stdout"].strip().splitlines()[-1]))
        results["engines"][name] = {
            **median_metrics(runs),
            "cold_total_ms": round(statistics.median(cold_list), 2),
            "peak_rss_mb": round(statistics.median(rss_list), 2),
        }

    out_path = os.environ.get("BENCH_OUT_JSON", os.path.join("benchmarks", "n2_results.json"))
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
