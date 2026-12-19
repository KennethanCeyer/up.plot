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
| `themeDark()` | `#000000` | `#ffffff` | `#68a88b` / `#c9767b` | Flat `wrapup` dark tokens + calm slate hierarchy |
| `themeLight()` | `#ffffff` | `#101216` | `#2e6e54` / `#a8464c` | Flat `wrapup` light tokens + `blog.sungmin.me` slate |
| `themeMonochromeDark()` | `#000000` | `#ffffff` | `#ffffff` / `#71717a` | Pure grayscale hierarchy |
| `themeMonochromeLight()` | `#ffffff` | `#101216` | `#101216` / `#71717a` | Print-ready ink-to-zinc tonal steps |
| `themeEditorialDark()` | `#09090b` | `#f4f4f6` | `#6ca88b` / `#c97a7e` | Zinc dark canvas + restrained mineral tones |
| `themeEditorialLight()` | `#fcfcfb` | `#111317` | `#2d6a4f` / `#a4464a` | Warm paper canvas + editorial pigments |

**Colormaps** (`fig.setColormap(name)`): `"slate"` / `"cobalt"` (default, architectural steel-slate), `"diverging"` (calm steel-neutral-terracotta), `"sage"` / `"emerald"` (botanical sage), `"amber"` (warm editorial ochre), `"ink"` (pure monochrome). Labels drawn over filled regions automatically select readable contrast via `contrastTextColor(hex)`.

### Quick Theme Customization

```up
import { figure, saveSvg, themeCustom, themeDark, themeEditorialLight, themeWithPalette } from up.plot

func main() {
    xs = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    ys = [42.0, 49.0, 54.0, 63.0, 76.0, 88.0]
    ema = [42.0, 44.8, 48.5, 54.3, 62.9, 71.2]

    # 1. Swap only the series palette while keeping flat wrapup surfaces & typography
    brand = themeWithPalette(themeDark(), ["#ffffff", "#8590a2", "#7593b5", "#68a88b"])

    # 2. Override canvas background, ink, and palette together
    paper = themeCustom(themeEditorialLight(), "paper", "#fbfaf7", "#141416", ["#141416", "#485e82", "#357268"])

    # 3. Override a single layer's color directly (last parameter of addLine/addBar/addArea/...)
    fig = figure()
        .setTitle("Brand Throughput")
        .setTheme(brand)
        .addArea("Throughput", xs, ys, "#ffffff")
        .addDashedLine("EMA", xs, ema, "#8590a2")
    saveSvg("brand.svg", fig)

    paperFig = figure().setTitle("Editorial Paper").setTheme(paper).addLine("EMA", xs, ema, "")
    saveSvg("paper.svg", paperFig)
}
```

<details>
<summary>Complete <code>PlotTheme</code> token fields (13 fields)</summary>

| Field | `themeDark()` | `themeLight()` | Role |
| --- | --- | --- | --- |
| `bg` / `panelBg` | `#000000` / `#0e0f12` | `#ffffff` / `#f6f7f9` | Outer canvas / flat borderless plot surface |
| `fg` / `muted` | `#ffffff` / `#8b92a1` | `#101216` / `#6b7280` | Focal primary ink / ticks & subtitles |
| `grid` / `axis` / `border` | `#1c1e24` / `#3f434e` / `#262626` | `#e7ebf1` / `#101216` / `#e5e7eb` | Hairline solid gridlines / spines / card border |
| `positive` / `negative` | `#68a88b` / `#c9767b` | `#2e6e54` / `#a8464c` | Restrained editorial gain/loss tones |
| `palette` | 8 hex stops | 8 hex stops | Focal-first monochrome + slate + editorial stops |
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
import { Figure, PlotTheme, figureSize, saveSvg, themeDark } from up.plot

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

func main() {
    fig = bulletChart("Service SLA Attainment (%)", 94.2, 96.0, 100.0, themeDark())
    saveSvg("bullet.svg", fig)
}
```

### Recipe 2: Multi-Panel Dashboard (`Subplots`)

Combine any built-in charts, tables, or custom charts into a single synchronized SVG or interactive HTML page:

<p align="center">
  <img src="./assets/custom_dashboard_dark.webp#gh-dark-mode-only" width="720" alt="Subplots executive dashboard (dark)" />
  <img src="./assets/custom_dashboard_light.webp#gh-light-mode-only" width="720" alt="Subplots executive dashboard (light)" />
</p>

```up
import file
import { figureSize, renderSubplotsSvg, saveSubplotsHtml, subplots, themeDark } from up.plot

func main() {
    th = themeDark()
    xs = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    trendFig = figureSize(460, 280).setTitle("Throughput").setTheme(th).setSmooth(true).addArea("Jobs", xs, [42.0, 49.0, 56.0, 64.0, 74.0, 86.0], "")
    gaugeFig = figureSize(460, 280).setTitle("Uptime").setTheme(th).addGauge("SLO %", 99.6, 95.0, 100.0, 99.0)
    worldMapFig = figureSize(460, 280).setTitle("Edge Nodes").setTheme(th).addWorldMap(["NA", "SA", "EU", "AF", "AS", "OC"], [84.0, 38.0, 76.0, 22.0, 92.0, 51.0])
    waterfallFig = figureSize(460, 280).setTitle("Margin Bridge").setTheme(th).addWaterfall(["Q1", "New", "Infra", "Q2"], [120.0, 48.0, -19.0, 149.0])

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
