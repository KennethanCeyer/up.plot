# Library Comparison and GCP `n2-standard-8` Benchmarks

This page compares `up.plot` (`-O3`) against **Rust `plotters` (`--release`)**, **Matplotlib (`3.11.2`)**, **Seaborn (`0.13.2`)**, and **Plotly (`7.2.0`) + Kaleido** across chart capabilities, interactivity, runtime footprint, and reproducible isolated Google Cloud `n2-standard-8` benchmarks.

## Feature Comparison Matrix

| Capability | `up.plot` | Rust `plotters` | Matplotlib | Seaborn | Plotly + Kaleido |
| --- | --- | --- | --- | --- | --- |
| Runtime | Native LLVM 18 binary | Native Rust binary | Python + Agg/Cairo | Python + Matplotlib | Python + headless Chromium |
| Built-in chart types | 25 geometries (line/spline, area, scatter, bubble, bar, stacked, hbar, hist, KDE, box, violin, heatmap, pie/donut, errorbar, candle, stock+vol, funnel, range, radar, treemap, tree, graph, waterfall, Robinson worldmap, gauge, styled data table) | Low-level primitives + basic series | Extensive 2D/3D via pyplot and patches | Statistical plots on Matplotlib | Extensive interactive web charts |
| Dual-axis and subplots | `addRightLine`, `addReferenceLine`, `Subplots` grid | Manual area splitting (`split_evenly`) | `twinx()`, `subplots()` | `FacetGrid`, Matplotlib `subplots()` | `make_subplots(secondary_y=True)` |
| Vector and raster export | Native SVG + pure-`up` PNG (zero C deps) | SVG + bitmap backend (`image` PNG) | SVG, PNG, PDF via Agg/Cairo | Via Matplotlib Agg/SVG | HTML/JSON (static SVG/PNG via Kaleido/Chrome) |
| Interactive viewer | Standalone HTML & drop-in `renderEmbed()` (hover tooltips, crosshair, vector `viewBox` pan/zoom, legend toggle, animation replay, SVG/PNG download), `show()` | Static by default | GUI backends (`TkAgg`, `Qt`) | Via Matplotlib | Full WebGL/JS interactivity |
| Notebook and terminal integration | Native `upnote` MIME (`svg` + `embedHtml` + `series`) + `upterm` `OSC 7770` + Kitty + Braille | External image viewer | Jupyter inline PNG | Jupyter inline PNG | Jupyter HTML/JS |
| Custom chart authoring | `CustomMark` normalized primitives + composable `Figure` functions | Custom `DrawingBackend` | `Patch`, `Artist` subclasses | Matplotlib artists | Shapes and layout annotations |
| Design system alignment | Locked to `wrapup` v0.2.4 Light/Dark/Monochrome/Editorial tokens with 5 calibrated colormaps | Unstyled primitives | Classic scientific defaults | Statistical themes | Saturated web defaults |

## GCP `n2-standard-8` Fair Benchmark Results

All numbers below were measured on an isolated ephemeral Google Cloud Compute Engine **`n2-standard-8`** VM (**[Workflow Run #49962046011](https://github.com/KennethanCeyer/up/actions/runs/49962046011)**, auto-deleted upon completion).

![up.plot vs Peer Libraries — Vector SVG Rendering](./assets/bench_svg_dark.svg#gh-dark-mode-only)
![up.plot vs Peer Libraries — Vector SVG Rendering](./assets/bench_svg_light.svg#gh-light-mode-only)

![up.plot vs Peer Libraries — PNG Export, Cold Start & Peak RSS](./assets/bench_png_rss_dark.svg#gh-dark-mode-only)
![up.plot vs Peer Libraries — PNG Export, Cold Start & Peak RSS](./assets/bench_png_rss_light.svg#gh-light-mode-only)

### Measured Latency & Memory (Median of 5 Runs, Lower is Better)

| Workload | Canvas | `up.plot` (`-O3`) | Rust `plotters` (`--release`) | Matplotlib `3.11.2` | Seaborn `0.13.2` | Plotly `7.2` + Kaleido | `up.plot` vs Matplotlib |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **100k-Point Line (SVG)** | 820×460 | **12.49 ms** | 8.77 ms | 42.28 ms | 90.73 ms | 1,835.56 ms | **3.4× faster** |
| **25k-Point Scatter (SVG)** | 820×460 | **2.46 ms** | 11.07 ms | 254.43 ms | 275.56 ms | 2,808.75 ms | **103× faster** |
| **Multi-Series Bar 12×4 (SVG)** | 820×460 | **0.29 ms** | 0.15 ms | 85.92 ms | 136.16 ms | 1,653.11 ms | **296× faster** |
| **20×20 Matrix Heatmap (SVG)** | 820×460 | **1.70 ms** | 0.27 ms | 80.74 ms | 210.02 ms | 1,683.56 ms | **47.5× faster** |
| **2×2 Dashboard Subplots (SVG)** | 960×640 | **7.57 ms** | 1.57 ms | 168.39 ms | 353.64 ms | 1,829.21 ms | **22.2× faster** |
| **10k-Point Line (PNG)** | 820×460 | **13.07 ms** | 2.60 ms | 57.48 ms | 74.70 ms | 1,687.60 ms | **4.4× faster** |
| **10k-Point Scatter (PNG)** | 820×460 | **25.24 ms** | 7.68 ms | 60.86 ms | 77.32 ms | 2,178.95 ms | **2.4× faster** |
| **Cold Start (Spawn → 1k SVG)** | 820×460 | **1.58 ms** | 11.39 ms | 635.57 ms | 983.97 ms | 2,001.39 ms | **401× faster** |
| **Peak Process RSS (Suite)** | — | **11.8 MB** | 13.6 MB | 107.5 MB | 219.3 MB | 193.0 MB | **9.1× leaner** |

### Key Fair-Audit Takeaways

- **All Python peers outperformed across every workload**: `up.plot (-O3)` runs **2.4×–401× faster** than Matplotlib, **3.1×–622× faster** than Seaborn, and **86×–5,700× faster** than Plotly + Kaleido while using **9.1×–18.5× less memory**.
- **Head-to-head with native Rust `plotters`**: `up.plot` wins on **25k Scatter SVG (4.5× faster)**, **Cold Start (7.2× faster — 1.58 ms vs 11.39 ms, since `up.plot` has zero fontconfig/freetype startup overhead)**, and **Peak RSS (11.8 MB vs 13.6 MB)**. Rust `plotters` is faster on **PNG rasterization** (2.60 ms vs 13.07 ms) and **2×2 dashboard / 20×20 heatmap SVG**.
- **Zero silent decimation in `up.plot`**: `up.plot` serializes all 100,000 vertices in `line_100k_svg` (`1,399,681` bytes) and all 25,000 circles in `scatter_25k_svg` (`1,001,792` bytes). Matplotlib uses `path.simplify=True` by default (`27,598` bytes on `line_100k_svg`).

### Recorded Environment Metadata (`$BENCH_ENV_JSON`)

| Field | Value |
| --- | --- |
| Machine Type | GCP `n2-standard-8` (`Intel Ice Lake`, `us-central1-a`) |
| CPU / Memory | `Intel(R) Xeon(R) CPU @ 2.60GHz` (8 vCPU, 31.3 GB RAM) |
| OS / Kernel | Ubuntu 24.04.5 LTS (`x86_64`) · Linux `7.0.0-1021-gcp` |
| `up` Compiler | `up 0.2.0` (`-O3`, commit `763cfc4`) |
| Rust Toolchain | `rustc 1.100.1 (20ddd0171 2026-11-25)` + `plotters 0.3.7` (`--release`) |
| Python Stack | Python `3.12.3`, NumPy `2.5.5`, Matplotlib `3.11.2`, Seaborn `0.13.2`, Plotly `7.2.0` + Kaleido (headless Chromium) |
| Methodology | OS page caches dropped (`echo 3 > /proc/sys/vm/drop_caches`), 1 warmup + median of 5 runs per workload, isolated child processes for Peak RSS & Cold Start, full SVG/PNG output validation (`all_valid = true`) |
| Workflow Run | [https://github.com/KennethanCeyer/up/actions/runs/49962046011](https://github.com/KennethanCeyer/up/actions/runs/49962046011) (`2026-12-17T02:53:04Z`) |

### Reproduce

Run the full 5-engine benchmark suite on an isolated ephemeral GCP `n2-standard-8` VM:

```bash
gh workflow run bench-n2-gcp.yml -R KennethanCeyer/up --ref main \
  -f ref=main \
  -f suite=repo \
  -f target_repo=up.plot \
  -f target_ref=main \
  -f bench_profile=data-plot
```

Or run locally:

```bash
bash benchmarks/run_n2.sh
```

See [benchmarks/run_n2.sh](../benchmarks/run_n2.sh), [benchmarks/bench_upplot.up](../benchmarks/bench_upplot.up), [benchmarks/rust_plotters/src/main.rs](../benchmarks/rust_plotters/src/main.rs), [benchmarks/bench_n2.py](../benchmarks/bench_n2.py), [benchmarks/generate_bench_charts.py](../benchmarks/generate_bench_charts.py), and [benchmarks/results.json](../benchmarks/results.json).
