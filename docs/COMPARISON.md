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
| Design system alignment | Locked to `wrapup` v0.2.24 Light/Dark/Monochrome/Editorial tokens with 5 calibrated colormaps | Unstyled primitives | Classic scientific defaults | Statistical themes | Saturated web defaults |

## GCP `n2-standard-8` Fair Benchmark Results

All numbers below were measured on an isolated ephemeral Google Cloud Compute Engine **`n2-standard-8`** VM (**[Workflow Run #50088493800](https://github.com/KennethanCeyer/up/actions/runs/50088493800)**, auto-deleted upon completion).

![up.plot vs Peer Libraries — Vector SVG Rendering](./assets/bench_svg_dark.svg#gh-dark-mode-only)
![up.plot vs Peer Libraries — Vector SVG Rendering](./assets/bench_svg_light.svg#gh-light-mode-only)

![up.plot vs Peer Libraries — PNG Export, Cold Start & Peak RSS](./assets/bench_png_rss_dark.svg#gh-dark-mode-only)
![up.plot vs Peer Libraries — PNG Export, Cold Start & Peak RSS](./assets/bench_png_rss_light.svg#gh-light-mode-only)

### Measured Latency & Memory (Median of 5 Runs, Lower is Better)

| Workload | Canvas | `up.plot` (`-O3`) | Rust `plotters` (`--release`) | Matplotlib `3.11.2` | Seaborn `0.13.2` | Plotly `7.2` + Kaleido | `up.plot` vs Rust `plotters` | `up.plot` vs Matplotlib |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **100k-Point Line (SVG)** | 820×460 | **3.07 ms** | 8.20 ms | 37.89 ms | 77.50 ms | 1,657.23 ms | **2.67× faster** | **12.4× faster** |
| **25k-Point Scatter (SVG)** | 820×460 | **1.01 ms** | 10.59 ms | 246.90 ms | 266.85 ms | 2,623.70 ms | **10.5× faster** | **245× faster** |
| **Multi-Series Bar 12×4 (SVG)** | 820×460 | **0.03 ms** | 0.15 ms | 80.06 ms | 123.85 ms | 1,522.57 ms | **5.10× faster** | **2,761× faster** |
| **20×20 Matrix Heatmap (SVG)** | 820×460 | **0.12 ms** | 0.26 ms | 72.13 ms | 194.22 ms | 1,508.25 ms | **2.28× faster** | **627× faster** |
| **2×2 Dashboard Subplots (SVG)** | 960×640 | **0.68 ms** | 1.55 ms | 152.56 ms | 319.19 ms | 1,656.18 ms | **2.30× faster** | **226× faster** |
| **10k-Point Line (PNG)** | 820×460 | **2.14 ms** | 2.34 ms | 52.63 ms | 66.47 ms | 1,521.60 ms | **1.09× faster** | **24.6× faster** |
| **10k-Point Scatter (PNG)** | 820×460 | **2.80 ms** | 7.42 ms | 55.25 ms | 69.11 ms | 1,973.02 ms | **2.65× faster** | **19.7× faster** |
| **Cold Start (Spawn → 1k SVG)** | 820×460 | **1.11 ms** | 10.33 ms | 513.47 ms | 813.53 ms | 1,779.85 ms | **9.32× faster** | **463× faster** |
| **Peak Process RSS (Suite)** | — | **11.5 MB** | 13.5 MB | 107.6 MB | 217.8 MB | 193.1 MB | **1.17× leaner** | **9.3× leaner** |

### Key Fair-Audit Takeaways

- **9/9 sweep across all 5 engines (including native Rust `plotters`)**: `up.plot (-O3)` beats **Rust `plotters (--release)`** by **1.09×–10.5×** across every single SVG, PNG, cold-start, and Peak RSS metric while matching exact pixel geometry and producing **8.4× smaller lossless RFC 2083 `PLTE` PNGs** (`14.1 KB` vs `118.7 KB` for 10k line; `34.9 KB` vs `294.5 KB` for 10k scatter).
- **All Python peers outperformed by 1–3 orders of magnitude**: `up.plot (-O3)` runs **12.4×–2,761× faster** than Matplotlib, **24.7×–4,271× faster** than Seaborn, and **541×–52,502× faster** than Plotly + Kaleido while using **9.3×–18.9× less memory**.
- **Zero silent decimation in `up.plot`**: `up.plot` serializes all 100,000 vertices in `line_100k_svg` (`799,964` bytes, matching Rust `plotters`'s `805,352` bytes) and all 25,000 circles in `scatter_25k_svg` (`901,827` bytes). Matplotlib uses `path.simplify=True` by default (`27,598` bytes on `line_100k_svg`).

### Recorded Environment Metadata (`$BENCH_ENV_JSON`)

| Field | Value |
| --- | --- |
| Machine Type | GCP `n2-standard-8` (`Intel Ice Lake`, `us-central1-a`) |
| CPU / Memory | `Intel(R) Xeon(R) CPU @ 2.60GHz` (8 vCPU, 31.3 GB RAM) |
| OS / Kernel | Ubuntu 24.04.5 LTS (`x86_64`) · Linux `7.0.0-1021-gcp` |
| `up` Compiler | `up 0.3.0` (`-O3`, commit `c64e7ba`) |
| Rust Toolchain | `rustc 1.100.1 (20ddd0171 2026-11-25)` + `plotters 0.3.7` (`--release`) |
| Python Stack | Python `3.12.3`, NumPy `2.5.5`, Matplotlib `3.11.2`, Seaborn `0.13.2`, Plotly `7.2.0` + Kaleido (headless Chromium) |
| Methodology | OS page caches dropped (`echo 3 > /proc/sys/vm/drop_caches`), 1 warmup + median of 5 runs per workload, isolated child processes for Peak RSS & Cold Start, full SVG/PNG output validation (`all_valid = true`) |
| Workflow Run | [https://github.com/KennethanCeyer/up/actions/runs/50088493800](https://github.com/KennethanCeyer/up/actions/runs/50088493800) (`2026-12-17T15:31:55Z`) |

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
