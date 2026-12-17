# Library Comparison and Benchmarks

This page compares `up.plot` against Matplotlib, Plotly, and Rust `plotters` across chart capabilities, interactivity, runtime footprint, and reproducible benchmark methodology.

## Feature Comparison Matrix

| Capability | `up.plot` | Matplotlib | Plotly | Rust `plotters` |
| --- | --- | --- | --- | --- |
| Runtime | Native LLVM 18 binary | Python + Agg/Cairo | Python + browser Plotly.js | Native Rust binary |
| Built-in chart types | 24 geometries (line/spline, area, scatter, bubble, bar, stacked, hbar, hist, KDE, box, violin, heatmap, pie/donut, errorbar, candle, stock+vol, funnel, range, radar, treemap, tree, graph, waterfall, worldmap, gauge) | Extensive 2D/3D via pyplot and patches | Extensive interactive web charts | Low-level primitives + basic series |
| Dual-axis and subplots | `addRightLine`, `addReferenceLine`, `Subplots` grid | `twinx()`, `subplots()` | `make_subplots(secondary_y=True)` | Manual area splitting |
| Vector and raster export | Native SVG + pure-`up` PNG (zero C deps) | SVG, PNG, PDF via Agg/Cairo | HTML/JSON (PNG requires Kaleido/Chrome) | SVG + bitmap backend |
| Interactive viewer | Standalone HTML & drop-in `renderEmbed()` (hover tooltips, crosshair, vector `viewBox` pan/zoom, legend toggle, animation replay, SVG/PNG download), `show()` | GUI backends (`TkAgg`, `Qt`) | Full WebGL/JS interactivity | Static by default |
| Notebook and terminal integration | Native `upnote` MIME (`svg` + `embedHtml` + `series`) + `upterm` `OSC 7770` + Kitty + Braille | Jupyter inline PNG | Jupyter HTML/JS | External image viewer |
| Custom chart authoring | `CustomMark` normalized primitives + composable `Figure` functions | `Patch`, `Artist` subclasses | Shapes and layout annotations | Custom `DrawingBackend` |
| Design system alignment | Locked to `wrapup` v0.2.4 Light/Dark/Monochrome/Editorial tokens with 5 calibrated colormaps | Classic scientific defaults | Saturated web defaults | Unstyled primitives |

## Migration Cheat Sheet

| Task | Matplotlib | Plotly | `up.plot` |
| --- | --- | --- | --- |
| Line + area chart | `ax.plot(x, y); ax.fill_between(x, y)` | `go.Scatter(x=x, y=y, fill="tozeroy")` | `figure().addArea("s", x, y, "")` |
| Bubble scatter | `ax.scatter(x, y, s=sizes)` | `px.scatter(x=x, y=y, size=sizes)` | `figure().addBubble("s", x, y, sizes, "")` |
| Heatmap | `ax.imshow(mat)` | `go.Heatmap(z=mat)` | `figure().addHeatmap(rows, cols, vals)` |
| Stock OHLC + volume | `mplfinance.plot(...)` | `go.Candlestick(...)` + bar subplot | `figure().addStock("SYM", o, h, l, c, v)` |
| Multi-panel grid | `fig, axs = plt.subplots(1, 2)` | `make_subplots(rows=1, cols=2)` | `subplots(1, 2, 920, 380).addPanel(...)` |
| Interactive display | `plt.show()` | `fig.show()` | `show(fig)` |

## Reproducible GCP `n2-standard-8` Benchmark Suite

Published rendering latency and memory numbers are measured exclusively on an isolated ephemeral Google Cloud Compute Engine `n2-standard-8` VM (8 vCPU, 32 GB RAM) using median of 5 isolated runs with output validation across `up.plot`, Matplotlib, and Plotly:

1. 1,000 point area and line SVG export
2. 5,000 point scatter SVG export
3. 10x10 matrix heatmap SVG export
4. 200 bar OHLC candlestick SVG export
5. Pure-`up` PNG raster export versus Matplotlib Agg PNG
6. Isolated cold start wall time and peak process RSS memory

Run the suite on an ephemeral GCP `n2-standard-8` runner:

```bash
gh workflow run bench-n2-gcp.yml -R KennethanCeyer/up --ref main \
  -f suite=repo \
  -f target_repo=up.plot \
  -f bench_profile=data-plot \
  -f bench_script=benchmarks/run_n2.sh
```

See [benchmarks/run_n2.sh](../benchmarks/run_n2.sh), [benchmarks/bench_upplot.up](../benchmarks/bench_upplot.up), and [benchmarks/bench_n2.py](../benchmarks/bench_n2.py).
