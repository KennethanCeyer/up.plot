# Customizing Themes and Authoring Custom Charts

This guide explains how `up.plot` applies visual tokens, how to configure custom palettes and colormaps, and how to build brand-new chart types using `CustomMark` primitives.

## Design System Themes and Palettes

`up.plot` ships with 4 flat minimalist themes aligned with the `uplang.dev` visual language. Every theme avoids drop shadows, uses tabular monospace ticks (`Roboto Mono`), and pairs high-contrast monochrome ink with restrained editorial pigments.

| Theme Function | Canvas | Primary Ink | Series Palette Style |
| --- | --- | --- | --- |
| `themeDark()` | `#000000` | `#ffffff` | Pure white primary with muted slate, sage, ochre, plum, and terracotta |
| `themeLight()` | `#ffffff` | `#101216` | Deep ink primary with muted cobalt, sage, ochre, plum, and terracotta |
| `themeMonochromeDark()` | `#000000` | `#ffffff` | Pure grayscale tonal steps for dense technical reports |
| `themeMonochromeLight()` | `#ffffff` | `#101216` | Pure ink-to-gray tonal steps for print and documentation |

### Creating a Custom Theme

Override the canvas, primary ink, and series palette while keeping typography and grid spacing intact:

```up
import up.plot

func main() {
    custom = themeCustom(
        themeLight(),
        "paper-slate",
        "#fcfcfa",
        "#18181b",
        ["#18181b", "#3d5a80", "#4f772d", "#9e5a40"]
    )

    fig = figure()
        .setTitle("Custom Editorial Palette")
        .setTheme(custom)
        .addLine("Primary", [1.0, 2.0, 3.0], [12.0, 19.0, 25.0], "")
        .addLine("Secondary", [1.0, 2.0, 3.0], [10.0, 14.0, 21.0], "")

    saveSvg("custom_theme.svg", fig)
}
```

### Selecting Colormaps

Heatmaps, funnels, treemaps, and world maps support 4 built-in colormaps via `setColormap(name)`:

| Colormap | Behavior | Typical Use |
| --- | --- | --- |
| `"slate"` | Sequential low-to-high monochrome slate ramp (default) | Regional maps, treemaps, throughput heatmaps |
| `"ink"` | Pure grayscale ramp matching monochrome documentation | Print diagrams, dense density grids |
| `"sage"` | Muted green sequential ramp | Completion rates, health matrices |
| `"diverging"` | Cool slate to neutral center to muted terracotta | Correlation matrices, signed deltas |

## Authoring Custom Charts with `CustomMark`

When a visualization does not match a built-in chart type, compose vector marks directly onto any `Figure` using normalized `[0, 1]` plot-area coordinates or raw SVG paths:

| Method | Coordinate Space | Description |
| --- | --- | --- |
| `addCustomRect(x, y, w, h, fill, stroke)` | Normalized `[0, 1]` | Rounded rectangle tile, confidence band, or highlight region |
| `addCustomCircle(cx, cy, r, fill, stroke)` | Normalized `[0, 1]` | Marker node, target ring, or custom glyph |
| `addCustomLine(x1, y1, x2, y2, stroke, width)` | Normalized `[0, 1]` | Reference threshold, slope connector, or regression guideline |
| `addCustomPath(pathD, fill, stroke, width)` | Canvas pixels | Arbitrary Bezier curves, polygons, or geographic shapes |
| `addCustomText(x, y, text, color)` | Normalized `[0, 1]` | Direct callout labels placed relative to the plot frame |

### Example: Building a Reusable Bullet Chart Function

Wrap `CustomMark` calls inside an ordinary `up` function to create a reusable domain chart component:

```up
import up.plot

func bulletChart(title: str, actual: float, target: float, maxVal: float, th: PlotTheme) -> Figure {
    aFrac = actual / maxVal
    tFrac = target / maxVal
    return figureSize(680, 180)
        .setTitle(title)
        .setTheme(th)
        .addCustomRect(0.0, 0.25, 1.0, 0.50, th.grid, "none")
        .addCustomRect(0.0, 0.25, 0.75, 0.50, th.border, "none")
        .addCustomRect(0.0, 0.36, aFrac, 0.28, th.fg, "none")
        .addCustomLine(tFrac, 0.18, tFrac, 0.82, th.positive, 2.4)
        .addCustomText(aFrac + 0.02, 0.56, formatFloat(actual, 1) + " / " + formatFloat(maxVal, 0), th.fg)
}

func main() {
    fig = bulletChart("Quarterly Reliability Target (%)", 99.4, 99.0, 100.0, themeDark())
    saveSvg("bullet.svg", fig)
}
```

Because custom charts return a standard `Figure`, they automatically inherit `saveSvg`, `savePng`, `saveHtml`, `renderTerminal`, `toUpnotePlotJson`, `show`, and `Subplots` composition.
