# Themes, Styling & Authoring Custom Charts

Customize colors to match your brand, control curves and annotations, or build brand-new chart types with `CustomMark` primitives and `Subplots`.

---

## 1. Built-In Themes & Colormaps

<p align="center">
  <img src="./assets/custom_palettes_dark.svg#gh-dark-mode-only" width="760" alt="Design-system palettes and colormaps (dark)" />
  <img src="./assets/custom_palettes_light.svg#gh-light-mode-only" width="760" alt="Design-system palettes and colormaps (light)" />
</p>

| Theme | Canvas (`bg`) | Ink (`fg`) | Gain / Loss | Style |
| --- | --- | --- | --- | --- |
| `themeDark()` | `#000000` | `#ffffff` | `#34d399` / `#fb7185` | Default `wrapup` dark tokens + crisp accents |
| `themeLight()` | `#ffffff` | `#101216` | `#059669` / `#e11d48` | Default `wrapup` light tokens + Swiss accents |
| `themeMonochromeDark()` | `#000000` | `#ffffff` | `#ffffff` / `#71717a` | Pure grayscale hierarchy |
| `themeMonochromeLight()` | `#ffffff` | `#101216` | `#101216` / `#71717a` | Print-ready ink-to-zinc tonal steps |
| `themeEditorialDark()` | `#09090b` | `#fafafa` | `#4ade80` / `#f87171` | Zinc dark canvas + mineral accents |
| `themeEditorialLight()` | `#fcfcfb` | `#111317` | `#15803d` / `#dc2626` | Warm paper canvas + editorial pigments |

**Colormaps** (`fig.setColormap(name)`): `"cobalt"` (default, sequential), `"diverging"` (correlation/signed deltas), `"emerald"` (uptime/retention), `"amber"` (thermal/latency), `"ink"` (monochrome). Labels drawn over filled regions automatically select readable contrast via `contrastTextColor(hex)`.

### Quick Theme Customization

```up
# 1. Swap only the series palette while keeping wrapup surfaces & typography
brand = themeWithPalette(themeDark(), ["#ffffff", "#38bdf8", "#a78bfa", "#34d399"])

# 2. Override canvas background, ink, and palette together
paper = themeCustom(themeEditorialLight(), "paper", "#fbfaf7", "#141416", ["#141416", "#2563eb", "#0d9488"])

# 3. Override a single layer's color directly (last parameter of addLine/addBar/addArea/...)
fig = figure().setTheme(brand).addArea("Throughput", xs, ys, "#38bdf8").addDashedLine("EMA", xs, ema, "#71717a")
```

<details>
<summary>Complete <code>PlotTheme</code> token fields (13 fields)</summary>

| Field | `themeDark()` | `themeLight()` | Role |
| --- | --- | --- | --- |
| `bg` / `panelBg` | `#000000` / `#111111` | `#ffffff` / `#fafafa` | Outer canvas / pills, headers, tooltips |
| `fg` / `muted` | `#ffffff` / `#a1a1aa` | `#101216` / `#52525b` | Primary text / ticks & subtitles |
| `grid` / `axis` / `border` | `#1f1f23` / `#3f3f46` / `#262626` | `#ececef` / `#d4d4d8` / `#eaeaea` | Gridlines / spines / card border |
| `positive` / `negative` | `#34d399` / `#fb7185` | `#059669` / `#e11d48` | Gains, bullish candles, `+` deltas / losses |
| `palette` | 8 hex stops | 8 hex stops | Auto-cycled via `th.seriesColor(i)` |
| `fontFamily` / `monoFamily` | Gilroy / Roboto Mono | Gilroy / Roboto Mono | Headings / tabular numbers & legends |

</details>

---

## 2. Styling Setters Cheat Sheet

| Setter | Default | Effect |
| --- | --- | --- |
| `setTitle(t)` / `setSubtitle(s)` | `""` | Header title (`16px`) + tabular mono subtitle (`11px`) |
| `setSmooth(true)` / `setPoints(true)` | `false` | Cubic Bezier splines / haloed point dots on Line & Area |
| `setAnimated(true)` | `false` | Pure-CSS draw/fade entrance animation (`prefers-reduced-motion` aware) |
| `setGrid(on)` / `setLegend(on)` | `true` | Toggle dashed gridlines / clickable legend chips |
| `setLogY(true)` / `setCellLabels(on)` | `false` / `true` | Log10 Y scale / numeric text inside heatmap cells |
| `addReferenceLine(y, label, color)` | — | Horizontal dashed SLA threshold with right-edge pill |
| `addAnnotation(x, y, text)` | — | Haloed data marker + rounded callout badge |

---

## 3. Building Your Own Custom Chart (`CustomMark`)

Compose custom domain charts in **normalized `[0, 1]` plot space** so resizing `figureSize(w, h)` scales every element automatically:

| Method | Space | Use For |
| --- | --- | --- |
| `addCustomRect(x, y, w, h, fill, stroke)` | `[0, 1]` | Progress bands, Gantt bars, KPI meters, swatch grids |
| `addCustomCircle(cx, cy, r, fill, stroke)` | `[0, 1]` | Milestone markers, status dots, custom nodes |
| `addCustomLine(x1, y1, x2, y2, stroke, w)` | `[0, 1]` | Target ticks, slope connectors, dividers |
| `addCustomPath(pathD, fill, stroke, w)` | Pixels | Arbitrary Bezier ribbons, arcs, silhouettes |
| `addCustomText(x, y, text, color)` | `[0, 1]` | Tabular KPI readouts, labels, callouts |

### Recipe 1: Reusable KPI Bullet Chart

Pass `th: PlotTheme` into a plain `up` function so your custom chart automatically supports every Light/Dark theme and every exporter (`saveSvg`, `savePng`, `renderEmbed`, `show`, `Subplots`):

<p align="center">
  <img src="./assets/custom_bullet_dark.webp#gh-dark-mode-only" width="720" alt="Custom KPI bullet chart (dark)" />
  <img src="./assets/custom_bullet_light.webp#gh-light-mode-only" width="720" alt="Custom KPI bullet chart (light)" />
</p>

```up
import up.plot

func bulletChart(title: str, actual: float, target: float, maxVal: float, th: PlotTheme) -> Figure {
    aFrac = actual / maxVal
    tFrac = target / maxVal
    return figureSize(820, 210)
        .setTitle(title)
        .setTheme(th)
        .addCustomRect(0.0, 0.26, 1.0, 0.44, th.grid, "none")          # full scale band
        .addCustomRect(0.0, 0.26, 0.85, 0.44, th.border, "none")       # warning threshold band
        .addCustomRect(0.0, 0.36, aFrac, 0.24, th.seriesColor(1), "none")
        .addCustomLine(tFrac, 0.18, tFrac, 0.78, th.positive, 2.6)     # target tick
        .addCustomCircle(aFrac, 0.48, 5.0, th.fg, th.bg)               # actual dot
        .addCustomText(0.02, 0.15, "Actual: " + formatFloat(actual, 1) + "%", th.fg)
        .addCustomText(0.84, 0.15, "Target " + formatFloat(target, 1) + "%", th.positive)
}
```

### Recipe 2: Multi-Panel Dashboard (`Subplots`)

Combine any built-in charts, tables, or custom charts into a single synchronized SVG or interactive HTML page:

<p align="center">
  <img src="./assets/custom_dashboard_dark.webp#gh-dark-mode-only" width="720" alt="Subplots executive dashboard (dark)" />
  <img src="./assets/custom_dashboard_light.webp#gh-light-mode-only" width="720" alt="Subplots executive dashboard (light)" />
</p>

```up
import up.plot

func main() {
    th = themeDark()
    dash = subplots(2, 2, 960, 650)
        .setTitle("Executive Telemetry Dashboard (Subplots)")
        .setTheme(th)
        .addPanel(trendFig)      # top-left
        .addPanel(gaugeFig)      # top-right
        .addPanel(worldMapFig)   # bottom-left
        .addPanel(waterfallFig)  # bottom-right

    _ = file.writeAll("dashboard.svg", renderSubplotsSvg(dash))
    saveSubplotsHtml("dashboard.html", dash)
}
```
