#!/usr/bin/env node
/**
 * Automated docstring extractor and 100% coverage checker for up.plot.
 *
 * Parses all `src/*.up` modules and generates:
 *   - docs/REFERENCE.md
 *   - website/src/data/reference.upx
 *
 * Usage:
 *   node scripts/gen-docs.mjs          # regenerate docs and verify 100% coverage
 *   node scripts/gen-docs.mjs --check  # fail if any symbol lacks a docstring or outputs drift
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const srcDir = path.join(repoRoot, "src");
const refMdPath = path.join(repoRoot, "docs", "REFERENCE.md");
const refUpxPath = path.join(repoRoot, "website", "src", "data", "reference.upx");
const checkMode = process.argv.includes("--check");

const MODULE_META = [
  {
    "id": "mod",
    "file": "mod.up",
    "title": "Package Entry Point",
    "summary": "Unified re-export of all up.plot themes, scales, stats, rasterizer, PDF, charts, modular SVG renderers, and exporters."
  },
  {
    "id": "theme",
    "file": "theme.up",
    "title": "Themes & Colorblind-Safe Palettes",
    "summary": "Design-system aligned Light/Dark/Monochrome/Editorial/Okabe-Ito themes, WCAG contrast helpers, and calibrated/perceptual colormaps (Viridis, Cividis, Plasma)."
  },
  {
    "id": "scale",
    "file": "scale.up",
    "title": "Axis Scales & Formatters",
    "summary": "Linear, Log10/Log2/LogE, Symlog, Sqrt/Power, and Datetime scales, nice tick generators, UTC calendar conversion, and SI/Percent/Currency/Sci formatters."
  },
  {
    "id": "stats",
    "file": "stats.up",
    "title": "Statistics, Contours, Hexbin & LTTB",
    "summary": "Histograms, 1D/2D Gaussian KDE, Tukey box stats, OLS regression with 95% confidence bands, LTTB downsampling, Marching Squares contours, Hexbinning, and label collision repulsion."
  },
  {
    "id": "raster",
    "file": "raster.up",
    "title": "Raster Canvas, PNG, Kitty, OSC 1337 & Braille",
    "summary": "Pure-up RGBA/Indexed framebuffers, native zlib PNG encoder, Kitty Graphics, iTerm2 OSC 1337, and Unicode Braille plots."
  },
  {
    "id": "pdf",
    "file": "pdf.up",
    "title": "Vector PDF 1.4 Renderer",
    "summary": "Zero-dependency pure-up publication-grade Vector PDF 1.4 exporter."
  },
  {
    "id": "chart",
    "file": "chart.up",
    "title": "Chart Facade",
    "summary": "Re-export facade for chart.types, chart.builders, chart.layers, and chart.facets."
  },
  {
    "id": "chart-types",
    "file": "chart/types.up",
    "title": "Chart Types & Constants",
    "summary": "35 chart geometry kind tags, orientation/legend constants, PlotAnnotation, ReferenceLine, SpanRegion, CustomMark, and PlotSeries."
  },
  {
    "id": "chart-builders",
    "file": "chart/builders.up",
    "title": "Figure State & Declarative Options",
    "summary": "Figure builder API for scales, formatters, dual axes, inverted axes, spans, reference lines, callouts, statistical overlays, and LTTB downsampling."
  },
  {
    "id": "chart-layers",
    "file": "chart/layers.up",
    "title": "Figure Layer Methods",
    "summary": "Fluent Figure.add* composition methods covering all 35 basic, statistical, scientific, hierarchical, geographic, and financial chart layers."
  },
  {
    "id": "chart-facets",
    "file": "chart/facets.up",
    "title": "Subplots & FacetGrid",
    "summary": "Multi-panel Subplots and ggplot2-style FacetGrid (facetWrap / facetGrid) containers with shared X/Y domain synchronization."
  },
  {
    "id": "world_data",
    "file": "world_data.up",
    "title": "Natural Earth 50m World Geometry",
    "summary": "Public-domain Natural Earth 50m Robinson-projected vector polygons, ISO-A2 codes, continent mappings, and graticules for 174 countries."
  },
  {
    "id": "svg",
    "file": "svg.up",
    "title": "SVG Renderer & Facet Orchestrator",
    "summary": "Top-level vector SVG dispatcher for single figures, synchronized Subplots, and FacetGrid small multiples."
  },
  {
    "id": "svg-canvas",
    "file": "svg/canvas.up",
    "title": "SVG Canvas & Fast Formatters",
    "summary": "XML escaping, zero-alloc StrBuf number formatters, accessible SVG headers, Empty Chart state, and NaN-safe curve builders."
  },
  {
    "id": "svg-axes",
    "file": "svg/axes.up",
    "title": "Cartesian PlotFrame & Axes",
    "summary": "Automatic margin layout, multi-scale projection, tick collision thinning/staggering/rotation, spines, spans, and reference lines."
  },
  {
    "id": "svg-legend-annot",
    "file": "svg/legend_annot.up",
    "title": "Legends, Annotations & Statistical Overlays",
    "summary": "Auto quadrant legend picker, docked legends, collision-repelled annotations and arrow callouts, statistical guides, OLS CI bands, and CustomMarks."
  },
  {
    "id": "svg-marks-basic",
    "file": "svg/marks_basic.up",
    "title": "Basic Cartesian SVG Marks",
    "summary": "High-throughput vector renderers for line/spline/area/fillBetween, scatter/bubble/strip, bar/stacked bar, histogram, box, and symmetric/asymmetric error bars."
  },
  {
    "id": "svg-marks-matrix",
    "file": "svg/marks_matrix.up",
    "title": "Matrix, Pie & Horizontal Bar Marks",
    "summary": "Fast 256-entry LUT heatmaps, discrete colorbars, pie/donut charts, and horizontal / stacked-horizontal bar charts."
  },
  {
    "id": "svg-marks-sci",
    "file": "svg/marks_sci.up",
    "title": "Scientific & Statistical SVG Marks",
    "summary": "Vector renderers for Violin+Swarm, Marching Squares Contour/Contourf, 2D Hexbin, 2D KDE, Polar/Wind Rose, Range, and Diff charts."
  },
  {
    "id": "svg-marks-hierarchy",
    "file": "svg/marks_hierarchy.up",
    "title": "Hierarchical, Flow & Executive Marks",
    "summary": "Vector renderers for Treemap, Tree, Graph, Sankey/Alluvial flow diagrams, Styled Table, Funnel, Gauge, and Radar charts."
  },
  {
    "id": "svg-marks-geo-fin",
    "file": "svg/marks_geo_fin.up",
    "title": "Geographic & Financial Marks",
    "summary": "Vector renderers for Natural Earth 50m Robinson WorldMap, OHLC Candlestick, Stock+Volume, and Waterfall charts."
  },
  {
    "id": "advanced",
    "file": "advanced.up",
    "title": "Advanced Renderer Facade",
    "summary": "Backward-compatible facade re-exporting scientific, hierarchical, geographic, financial, and annotation SVG renderers."
  },
  {
    "id": "export",
    "file": "export.up",
    "title": "Exporters & Interactive Embeds",
    "summary": "Disk SVG/PNG/High-DPI PNG/PDF/HTML/Embed exporters, interactive zoom/pan/crosshair/keyboard-nav embeds, show(), upterm OSC 7770, and upnote JSON."
  }
];

function parseDocLines(rawLines) {
  const lines = rawLines.map((l) => l.replace(/^\s*## ?/, ""));
  const summaryParts = [];
  const params = [];
  let returns = "";
  const exampleLines = [];
  let inExample = false;

  for (const line of lines) {
    const trimmed = line.trim();
    if (inExample) {
      exampleLines.push(line.replace(/^  /, ""));
      continue;
    }
    if (trimmed === "Example:" || trimmed === "Examples:") {
      inExample = true;
      continue;
    }
    if (trimmed.startsWith("@param ")) {
      const rest = trimmed.slice(7).trim();
      const sp = rest.indexOf(" ");
      if (sp > 0) {
        params.push({ name: rest.slice(0, sp), desc: rest.slice(sp + 1).trim() });
      } else {
        params.push({ name: rest, desc: "" });
      }
      continue;
    }
    if (trimmed.startsWith("@return ")) {
      returns = trimmed.slice(8).trim();
      continue;
    }
    if (trimmed.length > 0) {
      summaryParts.push(trimmed);
    }
  }

  return {
    summary: summaryParts.join(" "),
    params,
    returns,
    example: exampleLines.join("\n").trim()
  };
}

function parseFuncHeader(raw, isMethod) {
  const prefix = isMethod ? /^\s+(?:pub\s+)?func\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(/ : /^(?:pub\s+)?func\s+((?:\[*[A-Za-z_][A-Za-z0-9_]*\]*\.)?[A-Za-z_][A-Za-z0-9_.]*)\s*\(/;
  const m = raw.match(prefix);
  if (!m) return null;
  const name = m[1];
  const openIdx = raw.indexOf("(", m.index + m[0].length - 1);
  let depth = 0;
  let closeIdx = -1;
  for (let k = openIdx; k < raw.length; k++) {
    if (raw[k] === "(") depth += 1;
    else if (raw[k] === ")") {
      depth -= 1;
      if (depth === 0) {
        closeIdx = k;
        break;
      }
    }
  }
  if (closeIdx < 0) return null;
  const paramStr = raw.slice(openIdx + 1, closeIdx).trim();
  const rest = raw.slice(closeIdx + 1);
  const retMatch = rest.match(/^\s*->\s*([^\s{=]+)/);
  const retType = retMatch ? retMatch[1].trim() : null;
  return { name, paramStr, retType };
}

function parseModule(meta) {
  const filePath = path.join(srcDir, meta.file);
  const text = fs.readFileSync(filePath, "utf8");
  const lines = text.split(/\r?\n/);

  const symbols = [];
  const missing = [];
  let docBuffer = [];
  let currentClass = null;
  let braceDepth = 0;

  for (let i = 0; i < lines.length; i++) {
    const raw = lines[i];
    const trimmed = raw.trim();
    const lineNum = i + 1;

    if (trimmed.startsWith("##")) {
      docBuffer.push(raw);
      continue;
    }

    if (trimmed === "" || trimmed.startsWith("#")) {
      if (trimmed === "") {
        docBuffer = [];
      }
      continue;
    }

    // Top-level declarations (braceDepth === 0)
    if (braceDepth === 0) {
      const classMatch = raw.match(/^(?:pub\s+)?(class|struct|enum)\s+([A-Za-z_][A-Za-z0-9_]*)\b/);
      if (classMatch) {
        const kind = classMatch[1];
        const name = classMatch[2];
        const hasDoc = docBuffer.length > 0;
        const parsed = parseDocLines(docBuffer);
        if (!hasDoc || !parsed.summary) {
          missing.push(`${meta.file}:${lineNum} ${kind} ${name}`);
        }
        const sym = {
          id: `${meta.id}-${name.toLowerCase()}`,
          module: meta.id,
          moduleTitle: meta.title,
          file: `src/${meta.file}`,
          line: lineNum,
          kind,
          name,
          signature: `${kind} ${name}`,
          summary: parsed.summary,
          params: parsed.params,
          returns: parsed.returns,
          example: parsed.example,
          fields: [],
          methods: []
        };
        symbols.push(sym);
        currentClass = sym;
        docBuffer = [];
      } else {
        const constMatch = raw.match(/^(?:pub\s+)?const\s+([A-Za-z_][A-Za-z0-9_]*)\s*:\s*([^=]+)=\s*(.+)$/);
        if (constMatch) {
          const name = constMatch[1];
          const typeName = constMatch[2].trim();
          const val = constMatch[3].trim();
          const hasDoc = docBuffer.length > 0;
          const parsed = parseDocLines(docBuffer);
          if (!hasDoc || !parsed.summary) {
            missing.push(`${meta.file}:${lineNum} const ${name}`);
          }
          symbols.push({
            id: `${meta.id}-${name.toLowerCase()}`,
            module: meta.id,
            moduleTitle: meta.title,
            file: `src/${meta.file}`,
            line: lineNum,
            kind: "const",
            name,
            signature: `const ${name}: ${typeName} = ${val}`,
            summary: parsed.summary,
            params: parsed.params,
            returns: parsed.returns,
            example: parsed.example
          });
          docBuffer = [];
        } else {
          const funcMatch = parseFuncHeader(raw, false);
          if (funcMatch) {
            const name = funcMatch.name;
            const paramStr = funcMatch.paramStr;
            const retType = funcMatch.retType ? funcMatch.retType : "nil";
            const isReceiver = name.includes(".");
            const hasDoc = docBuffer.length > 0;
            const parsed = parseDocLines(docBuffer);
            if (!hasDoc || !parsed.summary) {
              missing.push(`${meta.file}:${lineNum} func ${name}`);
            }
            symbols.push({
              id: `${meta.id}-${name.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "")}`,
              module: meta.id,
              moduleTitle: meta.title,
              file: `src/${meta.file}`,
              line: lineNum,
              kind: isReceiver ? "method" : "func",
              name,
              signature: `func ${name}(${paramStr}) -> ${retType}`,
              summary: parsed.summary,
              params: parsed.params,
              returns: parsed.returns,
              example: parsed.example
            });
            docBuffer = [];
          } else {
            docBuffer = [];
          }
        }
      }
    } else if (braceDepth === 1 && currentClass) {
      // Inside a class body: capture fields and methods
      const methodMatch = parseFuncHeader(raw, true);
      if (methodMatch) {
        const mName = methodMatch.name;
        const paramStr = methodMatch.paramStr;
        const retType = methodMatch.retType ? methodMatch.retType : (mName === "init" ? currentClass.name : "nil");
        const fullName = `${currentClass.name}.${mName}`;
        const hasDoc = docBuffer.length > 0;
        const parsed = parseDocLines(docBuffer);
        if (!hasDoc || !parsed.summary) {
          missing.push(`${meta.file}:${lineNum} method ${fullName}`);
        }
        const mSym = {
          id: `${meta.id}-${fullName.toLowerCase().replaceAll(".", "-")}`,
          module: meta.id,
          moduleTitle: meta.title,
          file: `src/${meta.file}`,
          line: lineNum,
          kind: "method",
          owner: currentClass.name,
          name: fullName,
          shortName: mName,
          signature: `func ${fullName}(${paramStr}) -> ${retType}`,
          summary: parsed.summary,
          params: parsed.params,
          returns: parsed.returns,
          example: parsed.example
        };
        currentClass.methods.push(mSym);
        symbols.push(mSym);
        docBuffer = [];
      } else {
        const fieldMatch = raw.match(/^\s+([A-Za-z_][A-Za-z0-9_]*)\s*:\s*([A-Za-z0-9_<>, ]+)$/);
        if (fieldMatch && !trimmed.startsWith("func ")) {
          currentClass.fields.push({ name: fieldMatch[1], type: fieldMatch[2].trim() });
        }
        docBuffer = [];
      }
    } else {
      docBuffer = [];
    }

    // Track brace depth (strip strings and comments first)
    const stripped = raw.replace(/"(?:\\.|[^"\\])*"/g, "").replace(/#.*$/, "");
    for (const ch of stripped) {
      if (ch === "{") braceDepth += 1;
      else if (ch === "}") {
        braceDepth -= 1;
        if (braceDepth <= 0) {
          braceDepth = 0;
          currentClass = null;
        }
      }
    }
  }

  return {
    ...meta,
    symbols,
    missing
  };
}

function generateMarkdown(modules, stats) {
  const out = [];
  out.push("# up.plot API Reference");
  out.push("");
  out.push(
    `Complete API reference for \`up.plot\` covering ${stats.totalSymbols} exported symbols across ${stats.moduleCount} modules.`
  );
  out.push("");
  out.push("## Modules");
  out.push("");
  out.push("| Module | Source | Symbols | Description |");
  out.push("| --- | --- | ---: | --- |");
  for (const m of modules) {
    out.push(`| [${m.title}](#${m.id}) | \`src/${m.file}\` | ${m.symbols.length} | ${m.summary} |`);
  }
  out.push("");

  for (const m of modules) {
    out.push(`<a id="${m.id}"></a>`);
    out.push(`## ${m.title}`);
    out.push("");
    out.push(m.summary);
    out.push("");
    for (const sym of m.symbols) {
      out.push(`### \`${sym.name}\``);
      out.push("");
      out.push("```up");
      out.push(sym.signature);
      out.push("```");
      out.push("");
      out.push(sym.summary);
      out.push("");
      if (sym.fields && sym.fields.length > 0) {
        out.push("Fields:");
        for (const f of sym.fields) {
          out.push(`- \`${f.name}: ${f.type}\``);
        }
        out.push("");
      }
      if (sym.params.length > 0) {
        out.push("Parameters:");
        for (const p of sym.params) {
          out.push(`- \`${p.name}\`: ${p.desc}`);
        }
        out.push("");
      }
      if (sym.returns) {
        out.push(`Returns: ${sym.returns}`);
        out.push("");
      }
      if (sym.example) {
        out.push("```up");
        out.push(sym.example);
        out.push("```");
        out.push("");
      }
    }
  }

  return out.join("\n").trimEnd() + "\n";
}

function generateUpxData(modules, stats) {
  const modSummary = modules.map((m) => ({
    id: m.id,
    file: `src/${m.file}`,
    title: m.title,
    summary: m.summary,
    count: m.symbols.length
  }));

  const items = [];
  for (const m of modules) {
    for (const s of m.symbols) {
      items.push({
        id: s.id,
        module: s.module,
        moduleTitle: s.moduleTitle,
        file: s.file,
        line: s.line,
        kind: s.kind,
        name: s.name,
        signature: s.signature,
        summary: s.summary,
        params: s.params,
        returns: s.returns,
        example: s.example,
        fields: s.fields || []
      });
    }
  }

  return [
    "// AUTO-GENERATED by scripts/gen-docs.mjs from src/**/*.up docstrings. Do not edit by hand.",
    "",
    `export const REFERENCE_STATS = ${JSON.stringify(stats, null, 4)}`,
    "",
    `export const REFERENCE_MODULES = ${JSON.stringify(modSummary, null, 4)}`,
    "",
    `export const REFERENCE_ITEMS = ${JSON.stringify(items, null, 4)}`,
    ""
  ].join("\n");
}

function walkUpFiles(dir, prefix = "") {
  const out = [];
  for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
    const rel = prefix ? `${prefix}/${ent.name}` : ent.name;
    if (ent.isDirectory()) {
      out.push(...walkUpFiles(path.join(dir, ent.name), rel));
    } else if (ent.name.endsWith(".up")) {
      out.push(rel);
    }
  }
  return out;
}

function main() {
  // Verify every .up file in src/ (including subdirectories) is accounted for
  const actualFiles = walkUpFiles(srcDir).sort();
  const knownFiles = MODULE_META.map((m) => m.file).sort();
  for (const f of actualFiles) {
    if (!knownFiles.includes(f)) {
      console.error(`[gen-docs] error: src/${f} is not registered in MODULE_META`);
      process.exit(1);
    }
  }

  const modules = MODULE_META.map(parseModule);
  const allMissing = modules.flatMap((m) => m.missing);
  const totalSymbols = modules.reduce((acc, m) => acc + m.symbols.length, 0);
  const documentedSymbols = totalSymbols - allMissing.length;
  const coveragePct = totalSymbols === 0 ? 100 : Math.round((documentedSymbols / totalSymbols) * 1000) / 10;

  const stats = {
    moduleCount: modules.length,
    totalSymbols,
    documentedSymbols,
    coveragePct
  };

  if (allMissing.length > 0) {
    console.error(`[gen-docs] FAILED: ${allMissing.length} symbol(s) missing docstrings (${coveragePct}% coverage):`);
    for (const item of allMissing) {
      console.error(`  - ${item}`);
    }
    process.exit(1);
  }

  const mdContent = generateMarkdown(modules, stats);
  const upxContent = generateUpxData(modules, stats);

  if (checkMode) {
    let drift = false;
    if (!fs.existsSync(refMdPath) || fs.readFileSync(refMdPath, "utf8") !== mdContent) {
      console.error("[gen-docs] FAILED: docs/REFERENCE.md is out of sync with src/**/*.up");
      drift = true;
    }
    if (!fs.existsSync(refUpxPath) || fs.readFileSync(refUpxPath, "utf8") !== upxContent) {
      console.error("[gen-docs] FAILED: website/src/data/reference.upx is out of sync with src/**/*.up");
      drift = true;
    }
    if (drift) {
      console.error("[gen-docs] Run `node scripts/gen-docs.mjs` to regenerate reference files.");
      process.exit(1);
    }
    console.log(
      `[gen-docs] PASS: ${totalSymbols}/${totalSymbols} symbols documented (100% coverage) across ${modules.length} modules; REFERENCE.md and reference.upx are in sync.`
    );
    return;
  }

  fs.mkdirSync(path.dirname(refMdPath), { recursive: true });
  fs.mkdirSync(path.dirname(refUpxPath), { recursive: true });
  fs.writeFileSync(refMdPath, mdContent, "utf8");
  fs.writeFileSync(refUpxPath, upxContent, "utf8");
  console.log(
    `[gen-docs] Generated docs/REFERENCE.md and website/src/data/reference.upx (${totalSymbols} symbols, 100% docstring coverage).`
  );
}

main();
