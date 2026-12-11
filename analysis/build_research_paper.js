// Builds analysis/research-paper.docx from the final draft (drafts/2026-12-10-draft.md)
// and the figures in figures/. APA 7 student format: title page, 12-pt Times New Roman,
// double-spaced, 1-inch margins, page numbers top right, References on a new page,
// figures after the references, one per page, with number and title above and a Note below.
// Run from the repo root:  node analysis/build_research_paper.js
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Header, AlignmentType,
  PageNumber, LineRuleType,
} = require("docx");

const ROOT = path.resolve(__dirname, "..");
const DRAFT = path.join(ROOT, "drafts", "2026-12-10-draft.md");

const TITLE_PAGE = {
  title: "The Affordability Squeeze in Urban Honolulu",
  lines: [
    "Alan Jossef C. Garcia",
    "Micro and Macro-economic Foundations for Managers 73695",
    "Individual Research Paper",
    "December 11, 2026",
  ],
};

const FIGURES = [
  {
    file: "figure1-supply-demand.png", w: 1950, h: 1380,
    title: "Inelastic Supply, a Demand Increase, and the Effect of Upzoning",
    note: "Conceptual diagram, not drawn from data. E₁ to E₂: outside demand shifts D₁ to D₂, and with a steep S₁ the price rises sharply (P₁ to P₂). E₂ to E₃: upzoning flattens supply and shifts it right (S₂), so quantity rises and price eases (P₂ to P₃).",
  },
  {
    file: "figure2-hud-rent.png", w: 1950, h: 1170,
    title: "HUD Two-Bedroom Fair Market Rent Versus Rent Affordable at 30% of Median Family Income, Urban Honolulu, FY2016–FY2026",
    note: "Fair Market Rent is HUD's 40th-percentile gross rent (rent plus tenant-paid utilities). Affordable rent is 30% of HUD's area median family income (family, not household) divided by 12. Data from HUD (2025, 2026a, 2026b).",
  },
  {
    file: "figure3-price-to-income.png", w: 1950, h: 1140,
    title: "Oʻahu Median Single-Family Home Price as a Multiple of Honolulu County Median Household Income, 2016–2024",
    note: "Ratio is the median single-family resale price divided by median household income. Data from Honolulu Board of REALTORS® (2026) and U.S. Census Bureau (2026a).",
  },
];

const FONT = "Times New Roman";
const SIZE = 24; // half-points: 12 pt
const DOUBLE = { line: 480, lineRule: LineRuleType.AUTO, before: 0, after: 0 };

// Inline markup: *italic* and $X_{n}$ subscripts. Everything else is literal text.
function runs(text, base = {}) {
  const out = [];
  const re = /\*([^*]+)\*|\$([A-Za-z])_\{([0-9]+)\}\$/g;
  let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), ...base }));
    if (m[1] !== undefined) out.push(new TextRun({ text: m[1], italics: true, ...base }));
    else {
      out.push(new TextRun({ text: m[2], ...base }));
      out.push(new TextRun({ text: m[3], subScript: true, ...base }));
    }
    last = re.lastIndex;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), ...base }));
  return out;
}

const centered = (children, opts = {}) =>
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: DOUBLE, children, ...opts });
const blank = () => new Paragraph({ spacing: DOUBLE, children: [] });

// ---- read the draft
const md = fs.readFileSync(DRAFT, "utf8").split("\n");
const sections = []; // {heading, paras[]}
let cur = null;
for (const line of md) {
  if (line.startsWith("# ")) continue; // draft label
  if (line.startsWith("## ")) { cur = { heading: line.slice(3).trim(), paras: [] }; sections.push(cur); continue; }
  if (cur && line.trim()) cur.paras.push(line.trim());
}
const body = sections.filter((s) => s.heading !== "References");
const refs = sections.find((s) => s.heading === "References");

// ---- title page
const children = [];
for (let i = 0; i < 3; i++) children.push(blank());
children.push(centered([new TextRun({ text: TITLE_PAGE.title, bold: true })]));
children.push(blank());
for (const l of TITLE_PAGE.lines) children.push(centered([new TextRun(l)]));

// ---- body: first section's heading is the paper title (APA: no "Introduction" heading)
body.forEach((sec, i) => {
  children.push(centered(runs(sec.heading, { bold: true }), i === 0 ? { pageBreakBefore: true } : { keepNext: true }));
  for (const p of sec.paras) {
    children.push(new Paragraph({ spacing: DOUBLE, indent: { firstLine: 720 }, children: runs(p) }));
  }
});

// ---- references
children.push(centered([new TextRun({ text: "References", bold: true })], { pageBreakBefore: true }));
for (const r of refs.paras) {
  children.push(new Paragraph({ spacing: DOUBLE, indent: { left: 720, hanging: 720 }, children: runs(r) }));
}

// ---- figures, one per page
const WIDTH_PX = 624; // 6.5 in at 96 px/in
FIGURES.forEach((f, i) => {
  children.push(new Paragraph({ spacing: DOUBLE, pageBreakBefore: true, keepNext: true, children: [new TextRun({ text: `Figure ${i + 1}`, bold: true })] }));
  children.push(new Paragraph({ spacing: DOUBLE, keepNext: true, children: [new TextRun({ text: f.title, italics: true })] }));
  children.push(new Paragraph({
    keepNext: true,
    children: [new ImageRun({
      type: "png",
      data: fs.readFileSync(path.join(ROOT, "figures", f.file)),
      transformation: { width: WIDTH_PX, height: Math.round((WIDTH_PX * f.h) / f.w) },
      altText: { title: `Figure ${i + 1}`, description: f.title, name: `Figure ${i + 1}` },
    })],
  }));
  children.push(new Paragraph({ spacing: DOUBLE, children: [new TextRun({ text: "Note. ", italics: true }), ...runs(f.note)] }));
});

const doc = new Document({
  creator: "",
  title: TITLE_PAGE.title,
  styles: { default: { document: { run: { font: FONT, size: SIZE } } } },
  sections: [{
    properties: {
      page: { size: { width: 12240, height: 15840 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440, header: 720 } },
    },
    headers: {
      default: new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ children: [PageNumber.CURRENT] })] })] }),
    },
    children,
  }],
});

Packer.toBuffer(doc).then((buf) => {
  fs.writeFileSync(path.join(ROOT, "analysis", "research-paper.docx"), buf);
  console.log("wrote analysis/research-paper.docx");
});
