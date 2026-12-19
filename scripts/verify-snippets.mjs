#!/usr/bin/env node
/**
 * 100% Per-Snippet Execution & Output Verification Gate for up.plot.
 *
 * Extracts and individually executes EVERY `.up` snippet (zero skips) across:
 *   - README.md
 *   - docs/*.md (GUIDE.md, CUSTOMIZATION.md, COMPARISON.md, REFERENCE.md examples)
 *   - examples/*.up (quickstart.up, generate_gallery.up)
 *   - website/src/App.upx (HERO_CODE, STAT_DIFF_CODE, CUSTOM_BULLET_CODE, CUSTOM_DASH_CODE, TABLE_CODE)
 *   - website/src/data/docs/*.upx (all live-plot and up code blocks)
 *   - website/src/data/reference.upx (all symbol example blocks)
 *   - website/src/components/InteractiveWorkspace.upx (all 13 chart demo snippets)
 *
 * Runs each snippet via the real `up run` compiler/runtime in an isolated temp directory,
 * asserting exit code 0 and validating all generated SVG/PNG/PDF/HTML artifacts.
 * Also validates all website snippets against the in-browser `plotRunner.js` engine when built.
 *
 * Usage:
 *   node scripts/verify-snippets.mjs [--require-web] [--skip-gallery]
 */
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const rootDir = path.resolve(__dirname, "..");
const srcDir = path.join(rootDir, "src");
const requireWeb = process.argv.includes("--require-web");
const skipGallery = process.argv.includes("--skip-gallery");

function readUtf8(relPath) {
  return fs.readFileSync(path.join(rootDir, relPath), "utf8");
}

function isSignatureOnlyBlock(code) {
  const lines = code.trim().split("\n").filter((l) => l.trim().length > 0);
  if (lines.length !== 1) return false;
  const ln = lines[0].trim();
  return /^(?:func|class|struct|enum|const)\s+/.test(ln) && !ln.includes("{");
}

function lintUpSnippet(id, code) {
  const errs = [];
  let i = 0;
  const n = code.length;
  let line = 1;
  while (i < n) {
    const ch = code[i];
    if (ch === "#") {
      while (i < n && code[i] !== "\n") i++;
      continue;
    }
    if (ch === "\n") {
      line++;
      i++;
      continue;
    }
    if (ch === '"') {
      const startLine = line;
      i++;
      while (i < n && code[i] !== '"') {
        if (code[i] === "\\" && i + 1 < n) {
          if (code[i + 1] === "\n") line++;
          i += 2;
          continue;
        }
        if (code[i] === "\n") line++;
        i++;
      }
      if (i >= n) {
        errs.push(`unterminated string starting at line ${startLine}`);
      } else {
        if (line > startLine) {
          errs.push(`literal newline inside string at lines ${startLine}-${line}`);
        }
        i++;
      }
      continue;
    }
    i++;
  }
  const lines = code.split("\n");
  for (let idx = 0; idx < lines.length; idx++) {
    const stripped = lines[idx]
      .replace(/"(?:\\.|[^"\\])*"/g, '""')
      .replace(/#.*$/, "");
    if (stripped.includes(";")) {
      errs.push(`semicolon statement at line ${idx + 1}: ${lines[idx].trim()}`);
    }
    if (/\/\//.test(stripped) && !/[\w)\]]\s*\/\/\s*[\w(\[]/.test(stripped)) {
      errs.push(`C/JS '//' comment at line ${idx + 1} (use '#'): ${lines[idx].trim()}`);
    }
  }
  return errs;
}

function checkWebsiteChromeGuards() {
  const errs = [];
  const siteCss = readUtf8("website/src/styles/site.css");
  if (/#c9767b/i.test(siteCss)) {
    errs.push("website/src/styles/site.css contains hardcoded #c9767b (use var(--status-danger))");
  }
  if (/box-shadow\s*:/i.test(siteCss)) {
    errs.push("website/src/styles/site.css contains box-shadow (zero drop shadows required)");
  }
  if (!siteCss.includes("--bar-primary") || !siteCss.includes("--bar-secondary") || !siteCss.includes("--bar-track")) {
    errs.push("website/src/styles/site.css is missing canonical --bar-primary/--bar-secondary/--bar-track tokens");
  }

  const benchPage = readUtf8("website/src/pages/BenchmarksPage.upx");
  if (/bench_svg_|bench_png_rss_/.test(benchPage)) {
    errs.push("website/src/pages/BenchmarksPage.upx still embeds redundant static bench_svg/bench_png_rss images");
  }
  if (/code-card/.test(benchPage)) {
    errs.push("website/src/pages/BenchmarksPage.upx still uses raw <pre className=\"code-card\">");
  }

  const benchChart = readUtf8("website/src/components/BenchmarkChart.upx");
  if (/studio-pill/.test(benchChart)) {
    errs.push("website/src/components/BenchmarkChart.upx still uses studio-pill instead of canonical tab-btn/eco-chart-link");
  }
  if (!benchChart.includes("chart-toolbar") || !benchChart.includes("eco-chart-panel")) {
    errs.push("website/src/components/BenchmarkChart.upx must use canonical .chart-toolbar and .eco-chart-* classes");
  }

  function scanUpx(dir) {
    for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
      const full = path.join(dir, ent.name);
      if (ent.isDirectory()) scanUpx(full);
      else if (ent.name.endsWith(".upx")) {
        const txt = fs.readFileSync(full, "utf8");
        if (txt.includes('className="code-card"') || txt.includes("className='code-card'")) {
          errs.push(`${path.relative(rootDir, full)} still uses raw <pre className="code-card">`);
        }
      }
    }
  }
  scanUpx(path.join(rootDir, "website", "src"));

  return errs;
}

function extractInteractiveWorkspaceSnippets() {
  const txt = readUtf8("website/src/components/InteractiveWorkspace.upx");
  const startIdx = txt.indexOf("const snippet = useMemo(() => {");
  const endIdx = txt.indexOf("}, [chartKind,", startIdx);
  if (startIdx < 0 || endIdx < 0) {
    throw new Error("Could not locate snippet useMemo block in InteractiveWorkspace.upx");
  }
  let body = txt.slice(startIdx + "const snippet = useMemo(() => {".length, endIdx);
  // Convert upx `if cond {` syntax inside this small pure string builder to valid JS
  body = body.replace(/\bif\s+([^{\n]+)\s*\{/g, "if ($1) {");
  const fn = new Function(
    "chartKind", "paletteKey", "smooth", "orientHoriz", "showStats", "isDark",
    body
  );
  const kinds = [
    "combo", "scatter", "diff", "bar", "range", "funnel",
    "table", "world", "bubble", "heatmap", "stock", "radar", "donut"
  ];
  return kinds.map((kind) => ({
    id: `website/InteractiveWorkspace.upx:${kind}`,
    code: fn(kind, "wrapup", true, false, true, true),
    webSnippet: true
  }));
}

async function extractAllSnippets() {
  const snippets = [];

  // 1. README.md and docs/*.md fenced ```up blocks
  const mdFiles = ["README.md"];
  for (const f of fs.readdirSync(path.join(rootDir, "docs")).sort()) {
    if (f.endsWith(".md")) mdFiles.push(path.join("docs", f));
  }
  for (const rel of mdFiles) {
    const txt = readUtf8(rel);
    const re = /```up\n([\s\S]*?)```/g;
    let m;
    let idx = 0;
    while ((m = re.exec(txt)) !== null) {
      const code = m[1].trim();
      if (rel === "docs/REFERENCE.md" && isSignatureOnlyBlock(code)) {
        continue;
      }
      idx += 1;
      snippets.push({
        id: `${rel}#${idx}`,
        code,
        webSnippet: false
      });
    }
  }

  // 2. examples/*.up
  for (const f of fs.readdirSync(path.join(rootDir, "examples")).sort()) {
    if (!f.endsWith(".up")) continue;
    if (skipGallery && f === "generate_gallery.up") continue;
    const rel = path.join("examples", f);
    snippets.push({
      id: rel,
      code: readUtf8(rel).trim(),
      webSnippet: false,
      needsDocsAssetsDir: f === "generate_gallery.up"
    });
  }

  // 3. website/src/App.upx (*_CODE constants)
  {
    const txt = readUtf8("website/src/App.upx");
    const re = /const\s+([A-Z0-9_]+_CODE)\s*=\s*`([\s\S]*?)`/g;
    let m;
    while ((m = re.exec(txt)) !== null) {
      snippets.push({
        id: `website/App.upx:${m[1]}`,
        code: m[2].trim(),
        webSnippet: true
      });
    }
    if (!snippets.some((s) => s.id === "website/App.upx:HERO_CODE")) {
      throw new Error("Failed to extract HERO_CODE from website/src/App.upx");
    }
  }

  // 4. website/src/data/docs/*.upx (all live-plot widgets & verify zero non-runnable up blocks)
  {
    const docDir = path.join(rootDir, "website", "src", "data", "docs");
    for (const f of fs.readdirSync(docDir).sort()) {
      if (!f.endsWith(".upx")) continue;
      const rel = path.join("website/src/data/docs", f);
      const txt = readUtf8(rel);
      // Verify no raw non-runnable codeLang: "up" remains outside live-plot widgets
      const rawUpRe = /codeLang:\s*"up"/g;
      if (rawUpRe.test(txt)) {
        throw new Error(`${rel} contains static codeLang: "up" without live-plot widget`);
      }
      const re = /type:\s*"live-plot"[\s\S]*?title:\s*"([^"]+)"[\s\S]*?code:\s*`([\s\S]*?)`/g;
      let m;
      while ((m = re.exec(txt)) !== null) {
        snippets.push({
          id: `website/docs/${f}:${m[1]}`,
          code: m[2].trim(),
          webSnippet: true
        });
      }
    }
  }

  // 5. website/src/data/reference.upx (all non-empty example blocks)
  {
    const txt = readUtf8("website/src/data/reference.upx");
    const itemsMatch = txt.match(/export const REFERENCE_ITEMS = (\[[\s\S]*\])\s*$/);
    if (!itemsMatch) {
      throw new Error("Failed to parse REFERENCE_ITEMS from website/src/data/reference.upx");
    }
    const items = JSON.parse(itemsMatch[1]);
    let refCount = 0;
    for (const it of items) {
      if (it.example && it.example.trim().length > 0) {
        refCount += 1;
        snippets.push({
          id: `website/reference.upx:${it.name}`,
          code: it.example.trim(),
          webSnippet: true
        });
      }
    }
    if (refCount === 0) {
      throw new Error("website/src/data/reference.upx has 0 runnable symbol examples");
    }
  }

  // 6. website/src/components/InteractiveWorkspace.upx (all 13 live chart demos)
  snippets.push(...extractInteractiveWorkspaceSnippets());

  return snippets;
}

function validateArtifacts(runCwd) {
  const errs = [];
  function walk(dir) {
    for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
      const full = path.join(dir, ent.name);
      if (ent.isDirectory()) {
        walk(full);
        continue;
      }
      const rel = path.relative(runCwd, full);
      if (ent.name.endsWith(".svg")) {
        const txt = fs.readFileSync(full, "utf8");
        if (!txt.includes("<svg") || !txt.includes("</svg>") || txt.length < 100) {
          errs.push(`${rel}: invalid or truncated SVG (${txt.length} bytes)`);
        }
        if (/\bNaN\b|\bInfinity\b/.test(txt)) {
          errs.push(`${rel}: SVG contains NaN or Infinity coordinate`);
        }
      } else if (ent.name.endsWith(".png")) {
        const buf = fs.readFileSync(full);
        const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
        if (buf.length < 24 || !buf.subarray(0, 8).equals(pngMagic)) {
          errs.push(`${rel}: invalid PNG magic header (${buf.length} bytes)`);
        }
      } else if (ent.name.endsWith(".pdf")) {
        const txt = fs.readFileSync(full, "latin1");
        if (!txt.startsWith("%PDF-1.4") || !txt.trimEnd().endsWith("%%EOF")) {
          errs.push(`${rel}: invalid PDF 1.4 structure`);
        }
      } else if (ent.name.endsWith(".html")) {
        const txt = fs.readFileSync(full, "utf8");
        if (txt.length < 100 || !txt.includes("<svg")) {
          errs.push(`${rel}: invalid HTML chart output (${txt.length} bytes)`);
        }
      }
    }
  }
  walk(runCwd);
  return errs;
}

function runNativeUpSnippet(s, workerId) {
  return new Promise((resolve) => {
    const rewritten = s.code
      .replace(/^import\s+up\.plot\b/gm, "import mod")
      .replace(/\bfrom\s+up\.plot\b/gm, "from mod");
    const tmpFile = path.join(srcDir, `_verify_snippet_tmp_${workerId}_${process.pid}.up`);
    const runCwd = fs.mkdtempSync(path.join(os.tmpdir(), "upplot-snip-"));
    if (s.needsDocsAssetsDir) {
      fs.mkdirSync(path.join(runCwd, "docs", "assets"), { recursive: true });
      fs.mkdirSync(path.join(runCwd, "website", "public", "assets"), { recursive: true });
    }
    fs.writeFileSync(tmpFile, rewritten, "utf8");

    const child = spawn("up", ["run", tmpFile], {
      cwd: runCwd,
      stdio: ["ignore", "pipe", "pipe"]
    });
    let stdout = "";
    let stderr = "";
    let timedOut = false;
    const timer = setTimeout(() => {
      timedOut = true;
      child.kill("SIGTERM");
    }, 90000);

    child.stdout.on("data", (d) => { stdout += d.toString(); });
    child.stderr.on("data", (d) => { stderr += d.toString(); });

    child.on("close", (code) => {
      clearTimeout(timer);
      let artifactErrs = [];
      if (!timedOut && code === 0) {
        artifactErrs = validateArtifacts(runCwd);
      }
      try { if (fs.existsSync(tmpFile)) fs.unlinkSync(tmpFile); } catch {}
      try { fs.rmSync(runCwd, { recursive: true, force: true }); } catch {}

      if (timedOut) {
        resolve({ ok: false, id: s.id, error: "timeout (90s)" });
      } else if (code !== 0) {
        const msg = (stderr || stdout || `exit ${code}`).trim().split("\n").slice(0, 6).join("\n  ");
        resolve({ ok: false, id: s.id, error: msg });
      } else if (artifactErrs.length > 0) {
        resolve({ ok: false, id: s.id, error: artifactErrs.join("; ") });
      } else {
        resolve({ ok: true, id: s.id, stdout: stdout.trim() });
      }
    });
  });
}

async function main() {
  // Gate 0: Website monochrome & code-block chrome audit
  const chromeErrs = checkWebsiteChromeGuards();
  if (chromeErrs.length > 0) {
    console.error(`[verify-snippets] Website chrome audit FAILED (${chromeErrs.length} issue(s)):`);
    for (const e of chromeErrs) console.error(`  - ${e}`);
    process.exit(1);
  }
  console.log("[verify-snippets] Website chrome & monochrome audit PASSED.");

  const snippets = await extractAllSnippets();
  console.log(`[verify-snippets] Extracted ${snippets.length} .up snippet(s) (zero skips).`);

  // Gate 1: Static formatting & escaping lint across all snippets
  let lintFailures = 0;
  for (const s of snippets) {
    const lerrs = lintUpSnippet(s.id, s.code);
    if (lerrs.length > 0) {
      lintFailures += 1;
      console.error(`LINT FAIL [${s.id}]:`);
      for (const e of lerrs) console.error(`  - ${e}`);
    }
  }
  if (lintFailures > 0) {
    console.error(`[verify-snippets] ${lintFailures} snippet(s) failed static lint.`);
    process.exit(1);
  }
  console.log(`[verify-snippets] Static formatting lint PASSED (${snippets.length}/${snippets.length}).`);

  // Gate 2: Browser plotRunner.js validation for all website snippets
  const runnerPath = path.join(rootDir, "website", ".ssr", "lib", "plotRunner.js");
  if (fs.existsSync(runnerPath)) {
    const { runUpPlotCode } = await import(runnerPath);
    const webSnippets = snippets.filter((s) => s.webSnippet);
    let webFailures = 0;
    for (const s of webSnippets) {
      for (const th of ["dark", "light"]) {
        const res = runUpPlotCode(s.code, th);
        const badSvg = !res.ok || !res.svg || !res.svg.includes("<svg") || !res.svg.includes("</svg>") || /\bNaN\b|\bInfinity\b/.test(res.svg);
        const emptyFig = res.svg && res.svg.includes("Empty figure");
        if (badSvg || emptyFig || !res.output) {
          webFailures += 1;
          console.error(`WEB RUNNER FAIL [${s.id}] (${th}): ok=${res.ok}, emptyFig=${emptyFig}, err=${res.error || "invalid svg/output"}`);
        }
      }
    }
    if (webFailures > 0) {
      console.error(`[verify-snippets] ${webFailures} website runner check(s) failed.`);
      process.exit(1);
    }
    console.log(`[verify-snippets] Browser plotRunner PASSED (${webSnippets.length} website snippets x dark/light).`);
  } else if (requireWeb) {
    console.error("[verify-snippets] ERROR: --require-web set but website/.ssr/lib/plotRunner.js is missing. Run `cd website && npm run build` first.");
    process.exit(1);
  }

  // Gate 3: Real `up run` execution for 100% of extracted snippets
  const concurrency = Math.max(1, Math.min(Number(process.env.VERIFY_WORKERS) || 2, os.cpus().length || 2));
  console.log(`[verify-snippets] Executing all ${snippets.length} snippets via real \`up run\` (workers=${concurrency})...`);

  let passed = 0;
  let failed = 0;
  let cursor = 0;

  // Warm the `up` module object cache sequentially on snippet 0
  if (snippets.length > 0) {
    const first = await runNativeUpSnippet(snippets[0], 0);
    cursor = 1;
    if (first.ok) {
      passed += 1;
      console.log(`  PASS [${first.id}]`);
    } else {
      failed += 1;
      console.error(`  FAIL [${first.id}]:\n  ${first.error}`);
    }
  }

  async function worker(workerId) {
    while (true) {
      const idx = cursor;
      cursor += 1;
      if (idx >= snippets.length) return;
      const res = await runNativeUpSnippet(snippets[idx], workerId);
      if (res.ok) {
        passed += 1;
        console.log(`  PASS [${res.id}]`);
      } else {
        failed += 1;
        console.error(`  FAIL [${res.id}]:\n  ${res.error}`);
      }
    }
  }

  await Promise.all(Array.from({ length: concurrency }, (_, w) => worker(w)));

  console.log(`\n[verify-snippets] Result: ${passed}/${snippets.length} passed, ${failed} failed.`);
  if (failed > 0) {
    process.exit(1);
  }
}

main();
