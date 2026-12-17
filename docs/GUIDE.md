# User Guide

This guide walks through creating publication-grade visualizations across all 24 built-in chart geometries in `up.plot`, combining layers into dual-axis combos and multi-panel dashboards, and displaying interactive figures in browsers, `upnote`, and `upterm`.

## Choosing a Chart Geometry (24 Built-In Geometries)

| Family | Methods | Best Used For |
| --- | --- | --- |
| Trends & Combos | `addLine`, `addDashedLine`, `addArea`, `addRightLine`, `addReferenceLine` | Time series, smooth splines (`setSmooth`), moving averages, dual-axis combos |
| Categorical & Rankings | `addBar`, `addStackedBar`, `addHorizontalBar`, `addRange` | Category comparisons, stacked compositions, latency rankings, p10–p99 dumbbell spreads |
| Distributions | `addHistogram`, `addKde`, `addBox`, `addViolin`, `addErrorBar` | Latency tails, Silverman KDE density curves, Tukey quartiles, mirrored violins, confidence intervals |
| Relationships & Topologies | `addScatter`, `addBubble`, `addHeatmap`, `addGraph`, `addTree` | Correlation matrices, 3-variable bubble frontiers, directed DAGs, hierarchical node-link trees |
| Financial & Part-to-Whole | `addCandlestick`, `addStock`, `addWaterfall`, `addPie`, `addFunnel`, `addTreemap` | OHLC price + volume, cashflow bridges, conversion funnels, donut KPIs, balanced treemaps |
| Spatial, Polar & KPI | `addRadar`, `addWorldMap`, `addGauge` | Multi-axis scorecards, regional world choropleths, SLA semi-circular radial gauges |

## Visual Gallery Across Advanced Chart Families

### Bubble Frontier & Diverging Correlation Heatmap

| Inference Efficiency Bubble Frontier | Telemetry Correlation Matrix |
| :---: | :---: |
| <img src="./assets/chart_bubble_dark.svg#gh-dark-mode-only" width="400" alt="Bubble efficiency frontier" /><img src="./assets/chart_bubble_light.svg#gh-light-mode-only" width="400" alt="Bubble efficiency frontier" /> | <img src="./assets/chart_heatmap_dark.svg#gh-dark-mode-only" width="400" alt="Diverging correlation heatmap" /><img src="./assets/chart_heatmap_light.svg#gh-light-mode-only" width="400" alt="Diverging correlation heatmap" /> |

### Conversion Funnel & Tail Latency Range (Dumbbell)

| Developer Activation Funnel | Service Tail Latency Spread (p10–p99) |
| :---: | :---: |
| <img src="./assets/chart_funnel_dark.svg#gh-dark-mode-only" width="400" alt="Conversion funnel" /><img src="./assets/chart_funnel_light.svg#gh-light-mode-only" width="400" alt="Conversion funnel" /> | <img src="./assets/chart_range_dark.svg#gh-dark-mode-only" width="400" alt="Latency range dumbbell" /><img src="./assets/chart_range_light.svg#gh-light-mode-only" width="400" alt="Latency range dumbbell" /> |

### Hierarchical Tree, Balanced Treemap & Directed Network Graph

| Hierarchical Node-Link Tree | Weight-Balanced Treemap |
| :---: | :---: |
| <img src="./assets/chart_tree_dark.svg#gh-dark-mode-only" width="400" alt="Hierarchical tree" /><img src="./assets/chart_tree_light.svg#gh-light-mode-only" width="400" alt="Hierarchical tree" /> | <img src="./assets/chart_treemap_dark.svg#gh-dark-mode-only" width="400" alt="Balanced treemap" /><img src="./assets/chart_treemap_light.svg#gh-light-mode-only" width="400" alt="Balanced treemap" /> |

| Directed Execution DAG Graph | Quarterly Cashflow Waterfall |
| :---: | :---: |
| <img src="./assets/chart_graph_dark.svg#gh-dark-mode-only" width="400" alt="Directed network graph" /><img src="./assets/chart_graph_light.svg#gh-light-mode-only" width="400" alt="Directed network graph" /> | <img src="./assets/chart_waterfall_dark.svg#gh-dark-mode-only" width="400" alt="Cashflow waterfall" /><img src="./assets/chart_waterfall_light.svg#gh-light-mode-only" width="400" alt="Cashflow waterfall" /> |

### Equity Stock + Volume, World Map, Radar & Violin Distributions

| Equity OHLC and Volume | Global Edge Node World Map |
| :---: | :---: |
| <img src="./assets/chart_candle_dark.svg#gh-dark-mode-only" width="400" alt="Stock OHLC and volume" /><img src="./assets/chart_candle_light.svg#gh-light-mode-only" width="400" alt="Stock OHLC and volume" /> | <img src="./assets/chart_world_dark.svg#gh-dark-mode-only" width="400" alt="World choropleth map" /><img src="./assets/chart_world_light.svg#gh-light-mode-only" width="400" alt="World choropleth map" /> |

| Multi-Series Polar Radar | Mirrored Violin Distribution |
| :---: | :---: |
| <img src="./assets/chart_radar_dark.svg#gh-dark-mode-only" width="400" alt="Polar radar chart" /><img src="./assets/chart_radar_light.svg#gh-light-mode-only" width="400" alt="Polar radar chart" /> | <img src="./assets/chart_violin_dark.svg#gh-dark-mode-only" width="400" alt="Violin distribution chart" /><img src="./assets/chart_violin_light.svg#gh-light-mode-only" width="400" alt="Violin distribution chart" /> |

## Interactive Display with `show()`, Web Embeds, and `upnote`

Call `show(fig)` to adapt automatically to your runtime environment:

1. **Inside `upnote` (`UPNOTE_SESSION=1`)**: `show(fig)` emits `UPNOTE_MIME:application/vnd.up.plot+json:...` carrying the vector SVG, self-contained `embedHtml` interactive viewer, and structured series coordinates.
2. **Inside `upterm` (`TERM_PROGRAM=upterm`)**: `show(fig)` emits an `OSC 7770` rich protocol sequence for inline vector rendering inside the terminal pane.
3. **In CLI or web workflows**: `show(fig)` saves a standalone interactive HTML viewer with hover inspection across all 24 chart types, vertical crosshair snapping, razor-sharp SVG `viewBox` wheel zoom & drag pan, clickable legend series toggles, animation replay, and 1-click SVG/PNG download.

```up
import up.plot

func main() {
    fig = figure()
        .setTitle("Architecture Tree")
        .setTheme(themeDark())
        .setAnimated(true)
        .addTree(
            ["up.plot", "theme", "svg", "export", "palettes", "embed"],
            [-1, 0, 0, 0, 1, 3],
            [100.0, 24.0, 48.0, 28.0, 12.0, 28.0]
        )

    saveSvg("tree.svg", fig)
    saveEmbed("tree_embed.html", fig)
    saveHtml("tree.html", fig)
    print(show(fig))
}
```

For full palette token tables, colormaps, and step-by-step custom chart recipes (`CustomMark` + `Subplots`), see [docs/CUSTOMIZATION.md](./CUSTOMIZATION.md).
