// Unit tests for the CSV helpers inside annotator.html. No dependencies.
//   node eval-lab/annotator/test_annotator.mjs
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";
const html = readFileSync(new URL("./annotator.html", import.meta.url), "utf8");
const src = html.match(/<script id="csv-lib">([\s\S]*?)<\/script>/)[1];
const module = { exports: {} };
new Function("module", src)(module);
const { parseCSV, detectColumns, tableToRows, toCSV, normVerdict, detectDelimiter } = module.exports;
let n = 0; const t = (name, fn) => { fn(); n++; console.log("ok", name); };

t("quotes, escaped quotes, commas and newlines in fields", () => {
  const rows = parseCSV('id,input,output\r\n1,"a, b","line 1\nline ""2"""\r\n2,x,y\n');
  assert.deepEqual(rows, [["id","input","output"],["1","a, b",'line 1\nline "2"'],["2","x","y"]]);
});
t("BOM, blank lines and no trailing newline", () => {
  assert.deepEqual(parseCSV("\uFEFFid,input,output\n\n1,a,b"), [["id","input","output"],["1","a","b"]]);
});
t("semicolon and tab delimiters are detected", () => {
  assert.equal(detectDelimiter("id;input;output\n1;a;b"), ";");
  assert.deepEqual(parseCSV("id\tprompt\tresponse\n1\ta\tb")[1], ["1","a","b"]);
});
t("column aliases, any case", () => {
  const m = detectColumns(["Trace ID","Prompt","Model Output","Label","Notes"]);
  assert.deepEqual([m.id, m.input, m.output, m.pass_fail, m.note], [0,1,2,3,4]);
  const m2 = detectColumns(["question","answer"]);
  assert.deepEqual([m2.id, m2.input, m2.output], [-1,0,1]);
});
t("existing labels are normalised, missing ids are generated", () => {
  const tbl = parseCSV("question,answer,verdict\nq1,a1,pass\nq2,a2,FAIL\nq3,a3,");
  const rows = tableToRows(tbl, detectColumns(tbl[0]));
  assert.deepEqual(rows.map(r => [r.id, r.pass_fail]), [["R01","PASS"],["R02","FAIL"],["R03",""]]);
  assert.equal(normVerdict(" Yes "), "PASS");
});
t("round trip through toCSV", () => {
  const data = [["id","output"],["1",'He said "hi", then\nleft']];
  assert.deepEqual(parseCSV(toCSV(data)), data);
});
t("the embedded exercise parses: 20 rows, input and output filled", () => {
  const d = JSON.parse(html.match(/id="default-data">([\s\S]*?)<\/script>/)[1]);
  assert.equal(d.rows.length, 20);
  assert.ok(d.rows.every(r => r.input && r.output));
  assert.ok(d.policy.includes("Germany and Austria 2-4 business days") && !("context" in d));
  assert.ok(!("promptFix" in (d.round2 || {})));
});
t("data/ round 1 and round 2 CSVs match what the annotator gives and have the same 20 ids", () => {
  const dir = new URL("../examples/01-support-bot/data/", import.meta.url);
  const a = tableToRows(parseCSV(readFileSync(new URL("support-bot-round1.csv", dir), "utf8")), detectColumns(parseCSV(readFileSync(new URL("support-bot-round1.csv", dir), "utf8"))[0]));
  const bt = parseCSV(readFileSync(new URL("support-bot-round2-after-prompt-fix.csv", dir), "utf8"));
  const b = tableToRows(bt, detectColumns(bt[0]));
  assert.equal(a.length, 20); assert.equal(b.length, 20);
  assert.deepEqual(a.map(r => r.id), b.map(r => r.id)); assert.deepEqual(a.map(r => r.input), b.map(r => r.input));
  assert.ok(a.some((r, i) => r.output !== b[i].output));
  assert.ok(a.every(r => !r.pass_fail) && b.every(r => !r.pass_fail));
});
t("the shipped exercise CSV parses the same way the browser will read it", () => {
  const text = readFileSync(new URL("../examples/01-support-bot/start/eval-set.csv", import.meta.url), "utf8");
  const tbl = parseCSV(text), m = detectColumns(tbl[0]);
  const rows = tableToRows(tbl, m);
  assert.equal(rows.length, 20); assert.equal(rows[1].id, "S02"); assert.match(rows[1].output, /7-10 business days/);
});
t("round 2 data: same 20 ids and inputs as round 1, and the file on disk matches the embedded data", () => {
  const d = JSON.parse(html.match(/id="default-data">([\s\S]*?)<\/script>/)[1]);
  assert.deepEqual(d.round2.rows.map(r => r.id), d.rows.map(r => r.id));
  assert.ok(d.round2.rows.every((r, i) => r.input === d.rows[i].input && r.output));
  const text = readFileSync(new URL("../examples/01-support-bot/start/eval-set-round2.csv", import.meta.url), "utf8");
  const tbl = parseCSV(text), rows = tableToRows(tbl, detectColumns(tbl[0]));
  assert.deepEqual(rows.map(r => r.output), d.round2.rows.map(r => r.output));
});
t("round 2 answer key: 10 of 20 pass, S20 regresses, categories 1 / 3 / 3 / 3", () => {
  const d = JSON.parse(html.match(/id="default-data">([\s\S]*?)<\/script>/)[1]);
  const k1 = d.answerKey, k2 = d.round2.answerKey, ids = d.rows.map(r => r.id);
  assert.equal(ids.filter(i => k1[i].pass_fail === "PASS").length, 2);
  assert.equal(ids.filter(i => k2[i].pass_fail === "PASS").length, 10);
  assert.deepEqual(ids.filter(i => k1[i].pass_fail === "PASS" && k2[i].pass_fail === "FAIL"), ["S20"]);
  const tally = {}; ids.forEach(i => { const c = k2[i].category; if (c) tally[c] = (tally[c] || 0) + 1; });
  assert.deepEqual(tally, {"Applies the wrong rule to the case": 3, "Promises what the policy forbids": 1, "Doesn't hand over a case rule 10 says to hand over": 3, "Hands over a case the policy answers (new in round 2)": 3});
});
t("no monospace font anywhere in the page", () => {
  assert.ok(!/monospace|var\(--mono\)|Courier|Menlo|Consolas/i.test(html.replace(/<script type="application\/json"[\s\S]*?<\/script>/, "")));
});
console.log(`\n${n} tests passed`);
