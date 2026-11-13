import fs from 'node:fs/promises';
import { SpreadsheetFile, Workbook } from 'file:///C:/Users/sarth/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';

const root = 'C:/Users/sarth/Desktop/Asahi/dataset_reconciliation';
const out = 'C:/Users/sarth/Desktop/Asahi/outputs/human_review';
await fs.mkdir(out, { recursive: true });
const data = JSON.parse(await fs.readFile(`${root}/workbook_data.json`, 'utf8'));
const workbook = Workbook.create();

const summary = workbook.worksheets.add('Start here');
const review = workbook.worksheets.add('Review 413');
const literal = workbook.worksheets.add('Literal war 296');
const missed = workbook.worksheets.add('Possible misses');
const archive = workbook.worksheets.add('Archive 970');
const approved = workbook.worksheets.add('Approved corpus');

const navy = '#18334F';
const blue = '#DCE8F3';
const yellow = '#FFF2CC';
const font = 'Arial';

function toDate(value) {
  if (!value || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return value || '';
  const [y,m,d] = value.split('-').map(Number);
  return new Date(Date.UTC(y, m - 1, d));
}

function addTable(sheet, name, headers, rows, widths, options = {}) {
  sheet.showGridlines = false;
  const values = [headers, ...rows.map(r => headers.map(h => h === 'Publication date' ? toDate(r[h]) : (r[h] ?? '')))];
  sheet.getRangeByIndexes(0,0,values.length,headers.length).values = values;
  const lastRow = values.length;
  const lastCol = headers.length;
  const used = sheet.getRangeByIndexes(0,0,lastRow,lastCol);
  const table = sheet.tables.add(used.address, true, name);
  table.style = 'TableStyleMedium2';
  table.showFilterButton = true;
  sheet.getRangeByIndexes(0,0,1,lastCol).format = {
    fill: navy, font: { name: font, size: 10, bold: true, color: '#FFFFFF' },
    wrapText: true, verticalAlignment: 'center', horizontalAlignment: 'center'
  };
  if (lastRow > 1) {
    const body = sheet.getRangeByIndexes(1,0,lastRow-1,lastCol);
    body.format.font = { name: font, size: 10, color: '#202A34' };
    body.format.verticalAlignment = 'top';
    body.format.wrapText = true;
    body.format.rowHeight = options.rowHeight || 72;
    const dateCol = headers.indexOf('Publication date');
    if (dateCol >= 0) sheet.getRangeByIndexes(1,dateCol,lastRow-1,1).format.numberFormat = 'yyyy-mm-dd';
    const decisionCol = headers.indexOf('Human decision');
    if (decisionCol >= 0) {
      const colLetter = String.fromCharCode(65 + decisionCol);
      sheet.getRange(`${colLetter}2:${colLetter}${lastRow}`).dataValidation = { rule: { type: 'list', values: ['Include','Exclude','Revisit'] } };
      sheet.getRange(`${colLetter}2:${colLetter}${lastRow}`).format.fill = yellow;
    }
  }
  for (let c=0;c<widths.length;c++) sheet.getRangeByIndexes(0,c,lastRow,1).format.columnWidth = widths[c];
  sheet.freezePanes.freezeRows(1);
  if (headers.length > 5) sheet.freezePanes.freezeColumns(4);
  return table;
}

const reviewHeaders = [
  'Article ID','Headline','Publication date','Original Asahi URL','Subject-domain (preliminary)',
  'Additional subject domains (preliminary)','Subject-domain rationale (keyword cues)','Conflict category (screening cue)',
  'Keywords responsible for selection','Opening paragraph','Relevant article excerpt (rule-selected)',
  'Preliminary thematic relevance (heuristic)','Thematic rationale (heuristic)',
  'Preliminary narrative suitability (heuristic)','Narrative rationale (heuristic)',
  'Human decision','Reviewer notes','Article paragraphs','Body word count','Source provenance'
];
const reviewWidths = [11,42,14,42,28,36,52,29,34,62,62,23,45,25,45,18,48,13,13,42];
addTable(review,'CandidateReviewTable',reviewHeaders,data.review,reviewWidths,{rowHeight:110});
addTable(literal,'LiteralWarTable',reviewHeaders,data.literal,reviewWidths,{rowHeight:110});

const missHeaders = ['Article ID','Headline','Publication date','Original Asahi URL','Expanded-screen terms','Opening paragraph','Relevant article excerpt','Preliminary thematic relevance (heuristic)','Preliminary narrative suitability (heuristic)','Human decision','Reviewer notes','Source provenance'];
const missWidths = [11,42,14,42,34,62,62,27,28,18,34,42];
addTable(missed,'PossibleMissesTable',missHeaders,data.missed,missWidths,{rowHeight:105});

const archiveHeaders = ['Article ID','Headline','Publication date','Original Asahi URL','Body word count','Article paragraphs','In broad 413 screen','Source provenance'];
const archiveWidths = [11,48,14,46,18,18,21,50];
addTable(archive,'ArchiveTable',archiveHeaders,data.archive,archiveWidths,{rowHeight:34});

const approvedHeaders = reviewHeaders;
addTable(approved,'ApprovedCorpusTable',approvedHeaders,data.approved,reviewWidths,{rowHeight:110});

const cats = new Map();
for (const r of data.review) for (const c of String(r['Conflict category (screening cue)']).split(' | ')) cats.set(c,(cats.get(c)||0)+1);
const theme = new Map(), narrative = new Map();
for (const r of data.review) {
  const t=r['Preliminary thematic relevance (heuristic)']; theme.set(t,(theme.get(t)||0)+1);
  const n=r['Preliminary narrative suitability (heuristic)']; narrative.set(n,(narrative.get(n)||0)+1);
}
summary.showGridlines = false;
summary.getRange('A1').values = [['Approved computational research corpus']];
summary.getRange('A1').format = { font: { name: font, size: 16, bold: true, color: navy } };
summary.getRange('A3:B8').values = [
  ['Review collection','Count'],
  ['Complete archive',data.archive.length],
  ['Approved initial corpus',data.approved.length],
  ['Literal war matches (subset)',data.literal.length],
  ['Possible missed keyword leads',data.missed.length],
  ['Sentences segmented', 'Not yet measured'],
];
summary.getRange('A3:B3').format = { fill: navy, font: { name: font, size: 10, bold: true, color: '#FFFFFF' } };
summary.getRange('A3:B8').format.wrapText = true;
summary.getRange('A3:B8').format.columnWidth = 36;
summary.getRange('B4:B8').format.columnWidth = 18;
summary.getRange('A10:B10').values = [['How to use this workbook','']];
summary.getRange('A10:B10').format = { fill: navy, font: { name: font, size: 10, bold: true, color: '#FFFFFF' } };
summary.getRange('A11:B15').values = [
 ['1. Approved corpus','All 413 unique rows from Review 413 are approved for the initial computational corpus.'],
 ['2. Archive stays separate','The complete 970-article archive remains available as a separate expansion pool.'],
 ['3. No double counting','The 296 literal war matches are a subset of the 413 approved articles, not additional records.'],
 ['4. Subject domains','Preliminary subject domains can overlap; primary domain counts total 413. Conflict screening cues remain separate metadata.'],
 ['5. Independent dimensions','Thematic relevance and narrative suitability remain separate provisional assessments; neither changes inclusion.'],
];
summary.getRange('A11:A15').format.font = { name: font, size: 10, bold: true };
summary.getRange('A11:B15').format.wrapText = true;
summary.getRange('A11:A15').format.columnWidth = 25;
summary.getRange('B11:B15').format.columnWidth = 92;
summary.getRange('A17:B17').values = [['Conflict category cue counts','Articles (overlap allowed)']];
summary.getRange('A17:B17').format = { fill: navy, font: { name: font, size: 10, bold: true, color: '#FFFFFF' } };
const catRows=[...cats.entries()].sort((a,b)=>b[1]-a[1]).map(x=>[x[0],x[1]]);
summary.getRangeByIndexes(17,0,catRows.length,2).values=catRows;
summary.getRange('D17:E17').values = [['Preliminary thematic rating','Count']];
summary.getRange('D17:E17').format = { fill: navy, font: { name: font, size: 10, bold: true, color: '#FFFFFF' } };
summary.getRangeByIndexes(17,3,theme.size,2).values=[...theme.entries()].map(x=>[x[0],x[1]]);
summary.getRange('G17:H17').values = [['Preliminary narrative rating','Count']];
summary.getRange('G17:H17').format = { fill: navy, font: { name: font, size: 10, bold: true, color: '#FFFFFF' } };
summary.getRangeByIndexes(17,6,narrative.size,2).values=[...narrative.entries()].map(x=>[x[0],x[1]]);
const primaryDomains = new Map();
const allDomains = new Map();
for (const r of data.review) {
  const p=String(r['Subject-domain (preliminary)']||'Other relevant subject');
  primaryDomains.set(p,(primaryDomains.get(p)||0)+1);
  for (const d of [p,...String(r['Additional subject domains (preliminary)']||'').split(' | ').filter(Boolean)]) allDomains.set(d,(allDomains.get(d)||0)+1);
}
summary.getRange('J17:K17').values = [['Primary subject domain (heuristic)','Articles']];
summary.getRange('J17:K17').format = { fill: navy, font: { name: font, size: 10, bold: true, color: '#FFFFFF' } };
summary.getRangeByIndexes(17,9,primaryDomains.size,2).values=[...primaryDomains.entries()].map(x=>[x[0],x[1]]);
summary.getRange('J25:K25').values = [['Subject domain with any cue','Articles (overlap allowed)']];
summary.getRange('J25:K25').format = { fill: navy, font: { name: font, size: 10, bold: true, color: '#FFFFFF' } };
summary.getRangeByIndexes(25,9,allDomains.size,2).values=[...allDomains.entries()].map(x=>[x[0],x[1]]);
summary.getRange('A32:K34').values = [
 ['Important limitations','','','','','','','','','',''],
 ['Subject domains and relevance/suitability ratings are keyword-based preliminary cues, not human-validated labels. All 413 articles remain included regardless of the cues.','','','','','','','','','',''],
 ['No annotation, sentence segmentation, or model training has been started.','','','','','','','','','','']
];
summary.getRange('A32:K32').format = { fill: '#FCE4D6', font: { name: font, size: 10, bold: true, color: '#8A2D16' } };
summary.getRange('A33:K34').merge(true);
summary.getRange('A33:K34').format = { font: { name: font, size: 10, color: '#4B5563' }, wrapText: true, verticalAlignment: 'center' };
summary.getRange('A1:K34').format.verticalAlignment = 'center';
summary.getRange('A1:K34').format.font = { name: font, size: 10 };
summary.getRange('A1').format.font = { name: font, size: 16, bold: true, color: navy };
summary.getRange('A1:A34').format.columnWidth = 36;
summary.getRange('B1:B34').format.columnWidth = 18;
summary.getRange('D1:D34').format.columnWidth = 30;
summary.getRange('E1:E34').format.columnWidth = 16;
summary.getRange('G1:G34').format.columnWidth = 31;
summary.getRange('H1:H34').format.columnWidth = 15;
summary.getRange('J1:J34').format.columnWidth = 36;
summary.getRange('K1:K34').format.columnWidth = 22;
summary.freezePanes.unfreeze();

workbook.recalculate();
const preview = await workbook.render({ sheetName: 'Start here', range: 'A1:K34', scale: 1, format: 'png' });
await fs.writeFile(`${out}/summary_preview.png`, new Uint8Array(await preview.arrayBuffer()));
const reviewPreview = await workbook.render({ sheetName: 'Review 413', range: 'A1:H5', scale: 1, format: 'png' });
await fs.writeFile(`${out}/review_preview.png`, new Uint8Array(await reviewPreview.arrayBuffer()));
const xlsx = await SpreadsheetFile.exportXlsx(workbook);
await xlsx.save(`${out}/approved_computational_corpus_human_review.xlsx`);
const check = await workbook.inspect({ kind: 'region', sheetId: 'Review 413', range: 'A1:Q4', maxChars: 3000 });
const approveCheck = await workbook.inspect({ kind: 'region', sheetId: 'Approved corpus', range: 'A1:T4', maxChars: 3000 });
console.log(JSON.stringify({reviewRows:data.review.length,approvedRows:data.approved.length,literalRows:data.literal.length,missRows:data.missed.length,archiveRows:data.archive.length,inspect:check.ndjson,approvedInspect:approveCheck.ndjson}));
