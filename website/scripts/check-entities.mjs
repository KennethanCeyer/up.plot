import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const rootDir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const srcDir = path.join(rootDir, "src");
const distDir = path.join(rootDir, "dist");

const DOUBLE_ESCAPED_RE = /&amp;(?:amp|lt|gt|quot|apos|nbsp|#\d+|#x[0-9a-fA-F]+);/g;
const RAW_JSX_ENTITY_RE = /&(amp|lt|gt|quot|apos|nbsp|#\d+|#x[0-9a-fA-F]+);/g;

function walkFiles(dir, exts, out = []) {
  if (!fs.existsSync(dir)) return out;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      walkFiles(full, exts, out);
    } else if (exts.some((ext) => entry.name.endsWith(ext))) {
      out.push(full);
    }
  }
  return out;
}

const failures = [];

// 1. Audit website/src/*.upx for raw HTML entities in JSX text or UI strings
//    (allows explicit XML/HTML escape helpers such as `.replace(/&/g, "&amp;")`)
for (const file of walkFiles(srcDir, [".upx", ".jsx", ".tsx"])) {
  const rel = path.relative(rootDir, file);
  const lines = fs.readFileSync(file, "utf8").split(/\r?\n/);
  lines.forEach((line, idx) => {
    if (/\.replace\s*\(/.test(line) || /\.replaceAll\s*\(/.test(line)) return;
    const matches = line.match(RAW_JSX_ENTITY_RE);
    if (matches) {
      failures.push(`${rel}:${idx + 1}: raw HTML entity in source (${matches.join(", ")}): ${line.trim()}`);
    }
  });
}

// 2. Audit built dist/**/*.html for double-escaped HTML entities or raw entity leaks in text
if (!fs.existsSync(distDir)) {
  failures.push("dist/ directory not found; run website build before check-entities.");
} else {
  const htmlFiles = walkFiles(distDir, [".html"]);
  if (htmlFiles.length === 0) {
    failures.push("dist/ contains zero .html files.");
  }
  for (const file of htmlFiles) {
    const rel = path.relative(rootDir, file);
    const content = fs.readFileSync(file, "utf8");
    const dbl = content.match(DOUBLE_ESCAPED_RE);
    if (dbl) {
      failures.push(`${rel}: double-escaped HTML entity found (${[...new Set(dbl)].join(", ")})`);
    }
  }

  // 3. Audit built dist/**/*.js bundles for double-escaped entities or literal UI `&amp;` strings
  const jsFiles = walkFiles(distDir, [".js"]);
  if (jsFiles.length === 0) {
    failures.push("dist/ contains zero .js bundles.");
  }
  for (const file of jsFiles) {
    const rel = path.relative(rootDir, file);
    const content = fs.readFileSync(file, "utf8");
    const dbl = content.match(DOUBLE_ESCAPED_RE);
    if (dbl) {
      failures.push(`${rel}: double-escaped HTML entity in JS bundle (${[...new Set(dbl)].join(", ")})`);
    }
    // Check for literal "&amp;" inside JS UI text (ignore serializer `.replace(/&/g,"&amp;")` / `replaceAll("&","&amp;")`)
    const scrubbed = content
      .replace(/\.replace\(\s*\/&\/g\s*,\s*["']&amp;["']\s*\)/g, "")
      .replace(/\.replaceAll\(\s*["']&["']\s*,\s*["']&amp;["']\s*\)/g, "");
    const rawInJs = scrubbed.match(/&amp;/g);
    if (rawInJs) {
      failures.push(`${rel}: literal "&amp;" found ${rawInJs.length} time(s) in built JS bundle`);
    }
  }
}

if (failures.length > 0) {
  console.error("[check-entities] FAILED:");
  for (const f of failures) console.error("  - " + f);
  process.exit(1);
}

console.log("[check-entities] OK: zero raw or double-escaped HTML entities in src/ and dist/ HTML+JS bundles.");
