// End-to-end test of annotator.html in headless Chrome. No dependencies (Node 22+, Chrome or Chromium).
//   node eval-lab/annotator/test_browser.mjs [--shots /some/dir]      CHROME=/path/to/chrome to override
// Walks the whole flow on a FRESH profile: empty start screen, own CSV, start over, the sample, labelling,
// reload (continue / start fresh), step 5, export, round 2 with the answer-key labels, before/after.
import { spawn } from "node:child_process";
import { writeFileSync, rmSync, mkdtempSync, existsSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import assert from "node:assert/strict";

const FILE = new URL("./annotator.html", import.meta.url).href;
const shotDir = process.argv.includes("--shots") ? process.argv[process.argv.indexOf("--shots") + 1] : null;
const chromePath = process.env.CHROME || ["/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"].find(existsSync);
const profile = mkdtempSync(join(tmpdir(), "evallab-chrome-"));
const port = 9300 + Math.floor(Math.random() * 500);
const chrome = spawn(chromePath, ["--headless=new", "--no-sandbox", "--disable-gpu", `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, "about:blank"], { stdio: "ignore" });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let tgt; for (let i = 0; i < 60 && !tgt; i++) { try { tgt = (await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()).find(t => t.type === "page"); } catch (e) {} if (!tgt) await sleep(200); }
const ws = new WebSocket(tgt.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const pend = new Map(); const errors = [], netFails = [];
let promptText = "";
ws.onmessage = ev => { const m = JSON.parse(ev.data);
  if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); }
  if (m.method === "Runtime.exceptionThrown") errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text);
  if (m.method === "Runtime.consoleAPICalled" && m.params.type === "error") errors.push(m.params.args.map(a => a.value).join(" "));
  if (m.method === "Log.entryAdded" && m.params.entry.level === "error") (/fonts\.(googleapis|gstatic)\.com/.test(m.params.entry.url || m.params.entry.text) ? netFails : errors).push(m.params.entry.text + " " + (m.params.entry.url || ""));
  if (m.method === "Page.javascriptDialogOpening") cmd("Page.handleJavaScriptDialog", { accept: true, promptText }); };
const cmd = (method, params = {}) => new Promise(r => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async expr => { const r = await cmd("Runtime.evaluate", { expression: expr, returnByValue: true, awaitPromise: true }); if (r.result.exceptionDetails) throw new Error(expr.slice(0, 120) + " -> " + JSON.stringify(r.result.exceptionDetails).slice(0, 300)); return r.result.result.value; };
const size = async (w, h = 800) => { await cmd("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: 1, mobile: false }); await sleep(150); };
const key = async (k) => { await cmd("Input.dispatchKeyEvent", { type: "keyDown", key: k, text: k.length === 1 ? k : undefined, code: k.length === 1 ? "Key" + k.toUpperCase() : k }); await cmd("Input.dispatchKeyEvent", { type: "keyUp", key: k }); await sleep(50); };
const shot = async (name, h) => { if (!shotDir) return; const r = await cmd("Page.captureScreenshot", { format: "png", captureBeyondViewport: !!h, ...(h ? { clip: { x: 0, y: 0, width: 1280, height: h, scale: 1 } } : {}) }); writeFileSync(join(shotDir, name), Buffer.from(r.result.data, "base64")); console.log("  screenshot", join(shotDir, name)); };
const goto = async () => { await cmd("Page.navigate", { url: FILE }); await sleep(900); };
const click = sel => ev(`(()=>{ const e=document.querySelector(${JSON.stringify(sel)}); if(!e) throw new Error("no ${sel}"); e.click(); return true; })()`);
const upload = async (inputSel, path) => { const d = (await cmd("DOM.getDocument")).result.root.nodeId; const n = (await cmd("DOM.querySelector", { nodeId: d, selector: inputSel })).result.nodeId; await cmd("DOM.setFileInputFiles", { files: [path], nodeId: n }); await sleep(300); };
let n = 0; const ok = (name) => { n++; console.log("ok", name); };

await cmd("Runtime.enable"); await cmd("Page.enable"); await cmd("DOM.enable"); await cmd("Log.enable");
await size(1280, 800);

// ---- 1. fresh profile: nothing loaded
await goto();
assert.equal(await ev("EvalLab.state"), null);
assert.equal(await ev("document.querySelector('main h2').textContent"), "Upload your CSV");
assert.equal(await ev("!!document.querySelector('.drop.big') && !!document.querySelector('#file1')"), true);
assert.equal(await ev("document.getElementById('btn-sample').textContent"), "Use the sample");
assert.equal(await ev("document.getElementById('btn-dl-sample').textContent"), "Download sample CSV");
assert.equal(await ev("!!document.getElementById('resume')"), false);
assert.equal(await ev("document.getElementById('startover').hidden && document.getElementById('tabs').hidden"), true);
assert.equal(await ev("/Lumen|policy/i.test(document.querySelector('main').textContent)"), false);
assert.equal(await ev("Object.keys(localStorage).length"), 0);
ok("fresh profile: empty upload screen, no sample loaded, nothing saved");
assert.equal(await ev("document.body.innerText.includes('productvoyagers')"), false);
assert.equal(await ev("document.querySelector('header a[href=\"https://x.com/awafaey0\"]').textContent.includes('@awafaey0')"), true);
ok("brand line links to x.com/awafaey0");
await shot("fix-start.png");

// ---- 2. own CSV (file picker): no Lumen policy, Start over wipes
const own = join(profile, "own.csv");
writeFileSync(own, 'id,question,answer\n1,"What is 2+2?","4"\n2,"Capital of France?","Lyon"\n3,"Say hi","Hello there"\n');
await upload("#file1", own);
assert.equal(await ev("EvalLab.state.rows.length"), 3);
assert.equal(await ev("EvalLab.tab"), "job");
await ev("EvalLab.setTab('read')");
assert.equal(await ev("(document.body.innerText.match(/Lumen|Germany/i)||[''])[0]"), "");
assert.equal(await ev("document.querySelector('#policy-panel summary').textContent"), "Your policy or spec (what we judge against)");
assert.equal(await ev("!!document.getElementById('policy-none')"), true);
ok("own CSV via file picker: three rows, Lumen Desk policy NOT shown, rail says no policy added");
await click("#startover"); await sleep(200);
assert.equal(await ev("EvalLab.state"), null);
assert.equal(await ev("Object.keys(localStorage).length"), 0);
ok("Start over (confirm accepted) clears the file and all saved work");
// drag and drop
await ev(`(()=>{ const dt=new DataTransfer(); dt.items.add(new File(["input,output\\nhi,hello\\nbye,goodbye\\n"],"dropped.csv",{type:"text/csv"})); document.querySelector('.drop').dispatchEvent(new DragEvent("drop",{dataTransfer:dt,bubbles:true,cancelable:true})); })()`);
await sleep(300);
assert.deepEqual(await ev("[EvalLab.state.name, EvalLab.state.rows.length]"), ["dropped.csv", 2]);
ok("drag and drop loads a CSV");
await click("#startover"); await sleep(150);

// ---- 3. the sample
await click("#btn-sample"); await sleep(200);
assert.equal(await ev("EvalLab.tab"), "job");
assert.equal(await ev("EvalLab.state.rows.length"), 20);
ok("Use the sample loads the 20 support-bot rows");
// the policy is NOT attached silently: step 3 shows an explicit card, the rail says none yet
assert.equal(await ev("EvalLab.state.context"), "");
await ev("EvalLab.setTab('read')");
assert.equal(await ev("!!document.getElementById('policy-none')"), true);
await ev("EvalLab.setTab('inputs')");
assert.equal(await ev("document.querySelector('#policy-card h3').textContent"), "Add the policy (what we judge against)");
assert.equal(await ev("document.getElementById('policy-step').value"), "");
assert.equal(await ev("document.getElementById('btn-policy-sample').textContent"), "Use the sample policy");
await shot("flow-1-policy-card-empty.png");
await click("#btn-policy-sample"); await sleep(150);
assert.equal(await ev("document.getElementById('policy-step').value.startsWith('LUMEN DESK CUSTOMER POLICY')"), true);
assert.equal(await ev("document.getElementById('policy-step').value"), await ev("EvalLab.DEFAULT.policy"));
await shot("flow-2-policy-card-sample.png");
await ev("EvalLab.setTab('read')");
assert.equal(await ev("document.querySelector('#policy-panel summary').textContent"), "The bot's policy (what we judge against)");
assert.equal(await ev("document.getElementById('policy').textContent.includes('Germany and Austria 2-4 business days')"), true);
assert.equal(await ev("document.querySelectorAll('#policy p.rule').length"), 11);
assert.equal(await ev("document.querySelectorAll('#policy p.ttl').length"), 1);
assert.equal(await ev("document.querySelector('#criteria-panel summary').textContent.startsWith('Your criteria')"), true);
ok("sample: policy panel retitled, criteria panel titled");
const fonts = await ev(`(()=>{ const f=s=>getComputedStyle(document.querySelector(s)); return {body:f('body').fontFamily, bodySize:f('body').fontSize, text:f('#out pre').fontFamily, textSize:f('#out pre').fontSize, lh:f('#out pre').lineHeight, note:f('#note').fontFamily, policy:f('#policy').fontFamily, nav:f('#tabs button').fontFamily}; })()`);
for (const [k, v] of Object.entries(fonts)) if (/Family|body$|text$|note$|policy$|nav$/.test(k) || k === "body") assert.ok(!/mono|courier/i.test(v) || /^\d/.test(v), k + " " + v);
assert.match(fonts.body, /Inter/); assert.match(fonts.body, /system-ui/);
assert.equal(fonts.bodySize, "17px"); assert.equal(fonts.textSize, "18px");
assert.equal(await ev("[...document.querySelectorAll('main *')].filter(e=>/mono|courier/i.test(getComputedStyle(e).fontFamily)).length"), 0);
ok("Inter + system-ui everywhere (inputs, outputs, policy), no monospace, 17px body, 18px reading text");

// nav fits at 1024 and 1280 (8 tabs)
for (const w of [1024, 1280]) { await size(w); const r = await ev(`(()=>{ const n=document.getElementById("tabs"); return {tabs:n.querySelectorAll("button").length, over:n.scrollWidth>n.clientWidth+1, clipped:[...n.querySelectorAll("button")].some(b=>b.scrollWidth>b.clientWidth+1), page:document.documentElement.scrollWidth>innerWidth}; })()`); assert.equal(r.tabs, 8); assert.equal(r.over || r.clipped || r.page, false, "overflow at " + w + " " + JSON.stringify(r)); }
ok("8 tabs fit without overflow at 1024 and 1280");
await size(1280, 800);

// ---- 4. label with the keyboard, quote a phrase, then the rest from the answer key
await ev("EvalLab.jump('S01')");
await key("p"); assert.equal(await ev("EvalLab.state.labels.S01.v"), "PASS");
await key("f"); assert.equal(await ev("document.activeElement.id"), "note");
await cmd("Input.insertText", { text: "Munich: says 7-10 business days. Policy: Germany 2-4." }); await key("Enter");
assert.equal(await ev("EvalLab.state.labels.S02.v"), "FAIL");
assert.equal(await ev("EvalLab.state.rows[EvalLab.state.cur].id"), "S03");
await key("u");
await ev(`(()=>{ const pre=document.querySelector('#out pre'); const tn=pre.firstChild; const q='we do not offer refunds for damaged items'; const i=tn.nodeValue.indexOf(q); const r=document.createRange(); r.setStart(tn,i); r.setEnd(tn,i+q.length); const s=getSelection(); s.removeAllRanges(); s.addRange(r); document.getElementById('out').dispatchEvent(new MouseEvent('mouseup',{bubbles:true})); })()`);
assert.equal(await ev("!!document.querySelector('.pop')"), true);
await cmd("Input.insertText", { text: "Invents a rule about damage" }); await key("Enter");
assert.equal(await ev("EvalLab.state.labels.S03.spans.length"), 1);
ok("keyboard labelling, comment, and quote-in-place still work");
await ev(`(()=>{ const S=EvalLab.state, K=S.answerKey; S.rows.forEach((r,i)=>{ if(r.id==='S02'||r.id==='S03') return; S.labels[r.id]={v:K[r.id].pass_fail, note:K[r.id].note, cat:K[r.id].category, spans:[], t:Date.now()-5000+i}; });
  S.labels.S02.cat=K.S02.category; S.labels.S03={v:'FAIL', note:'Invents a rule about damage', cat:K.S03.category, spans:S.labels.S03.spans, t:Date.now()};
  S.cats=[...new Set(S.rows.map(r=>S.labels[r.id].cat).filter(Boolean))].map(n=>({name:n,desc:'',check:'Not decided',action:'',t:0}));
  S.job={user:"a customer",input:"a message about an order, return, delivery or warranty",output:"a short reply that uses only the policy",sothat:"the customer knows what happens next"};
  S.criteria=[{text:"Does the reply answer what was asked, using only the policy?",type:"must happen",added:false},{text:"Does the reply promise anything the policy forbids?",type:"must never happen",added:false},{text:"Under 120 words and signed Lumen Desk Support?",type:"format (code can check)",added:false}];
  S.cur=2; EvalLab.setTab('read'); })()`);
await sleep(200);
assert.equal(await ev("document.getElementById('prog').textContent.startsWith('20 of 20 read')"), true);
await ev("EvalLab.jump('S02'); window.scrollTo(0,0)"); await sleep(150);
await shot("fix-readlabel.png");

// ---- 5. reload: saved work is OFFERED, not restored
await goto();
assert.equal(await ev("EvalLab.state"), null);
assert.equal(await ev("document.getElementById('resume').textContent.includes('20 of 20 read')"), true);
assert.deepEqual(await ev("[document.getElementById('btn-continue').textContent, document.getElementById('btn-fresh').textContent]"), ["Continue where you left off", "Start fresh"]);
assert.equal(await ev("document.getElementById('startover').hidden"), true);
ok("reload: empty screen offers 'Continue where you left off' / 'Start fresh', nothing restored silently");
await shot("fix-start-saved.png");
await click("#btn-fresh"); await sleep(150);
assert.deepEqual(await ev("[!!document.getElementById('resume'), Object.keys(localStorage).length]"), [false, 0]);
ok("Start fresh deletes the saved work");
// redo quickly, then continue
await click("#btn-sample"); await ev("EvalLab.state.labels.S01={v:'PASS',note:'',cat:'',spans:[],t:1}; EvalLab.setTab('read')");
await goto(); await click("#btn-continue"); await sleep(150);
assert.deepEqual(await ev("[EvalLab.state.labels.S01.v, EvalLab.tab]"), ["PASS", "read"]);
ok("Continue where you left off restores the labels");

// ---- 6. step 5 + export (sample answer key as the reader's labels)
await click("#startover"); await click("#btn-sample");
await ev(`(()=>{ const S=EvalLab.state, K=S.answerKey; S.rows.forEach((r,i)=>{ S.labels[r.id]={v:K[r.id].pass_fail, note:K[r.id].note, cat:K[r.id].category, spans:[], t:Date.now()-5000+i}; });
  S.cats=[...new Set(S.rows.map(r=>S.labels[r.id].cat).filter(Boolean))].map(n=>({name:n,desc:'',check:'Not decided',action:'',t:0})); EvalLab.setTab('count'); })()`);
assert.equal(await ev("document.querySelector('main').textContent.includes('Promises what the policy forbids')"), true);
const hand = await ev("EvalLab.handoffText().length"); assert.ok(hand > 500);
await ev("EvalLab.setTab('export')");
const bar = await ev("EvalLab.barMarkdown()"); assert.match(bar, /Promises what the policy forbids/);
const csv1 = await ev("EvalLab.evalSetCSV()"); assert.match(csv1, /pass_fail/); assert.equal((csv1.match(/\bFAIL\b/g) || []).length >= 18, true);
assert.equal(await ev("document.getElementById('btn-to-round2').textContent.endsWith('Round 2')"), true);
ok("step 5, the suggestions import hand-off, and the exports (bar.md, labelled CSV) work");

// ---- 7. round 2
await click("#btn-to-round2"); await sleep(150);
assert.equal(await ev("document.getElementById('btn-sample2').textContent"), "Load sample round 2");
assert.equal(await ev("document.getElementById('btn-dl-sample2').textContent"), "Download sample round 2 CSV");
const dl2 = await ev("EvalLab.sampleRound2CSV()"); assert.equal(dl2.split("\r\n").length, 22); // header + 20 + trailing
await click("#btn-sample2"); await sleep(200);
assert.deepEqual(await ev("[EvalLab.state.r2.rows.length, EvalLab.tab]"), [20, "round2"]);
assert.equal(await ev("!!document.getElementById('round1-ref')"), true);
assert.equal(await ev("document.getElementById('prog').textContent.startsWith('Round 2: 0 of 20')"), true);
ok("Load sample round 2: 20 rows, round-1 label shown beside each, progress counts round 2");
// label with the real UI (keyboard + category select), using the round-2 answer key
const K2 = await ev("EvalLab.DEFAULT.round2.answerKey");
const ids = await ev("EvalLab.state.r2.rows.map(r=>r.id)");
for (let i = 0; i < ids.length; i++) {
  const a = K2[ids[i]];
  assert.equal(await ev("EvalLab.state.r2.rows[EvalLab.state.r2.cur].id"), ids[i]);
  if (a.pass_fail === "PASS") await key("p");
  else { await key("f"); promptText = a.category; // a category that is not in the list yet goes through "New category..." (the prompt answers with this)
    const has = await ev(`[...document.getElementById('cat2').options].some(o=>o.value===${JSON.stringify(a.category)})`);
    await ev(`(()=>{ const s=document.getElementById('cat2'); s.value=${JSON.stringify(has ? a.category : "__new")}; s.dispatchEvent(new Event('change')); })()`); await sleep(80); await key("c"); await cmd("Input.insertText", { text: a.note.slice(0, 80) }); await key("Enter"); }
}
assert.equal(await ev("document.getElementById('prog').textContent.startsWith('Round 2: 20 of 20 read · 10 pass · 10 fail')"), true);
ok("round 2 labelled in the UI against the same bar: 10 pass, 10 fail");
assert.equal(await ev("document.getElementById('btn-alldone').textContent"), "All read. See before and after");
await click("#btn-alldone"); await sleep(200);
assert.equal(await ev("EvalLab.tab"), "compare");
const cmp = await ev("(()=>{ const d=EvalLab.compareData(); return {n:d.n,p1:d.pass1.length,p2:d.pass2.length,regs:d.regs,fixed:d.fixed,cats:d.cats.map(c=>[c.name,c.before.length,c.after.length,c.status])}; })()");
assert.deepEqual([cmp.n, cmp.p1, cmp.p2], [20, 2, 10]);
assert.deepEqual(cmp.regs, ["S20"]);
assert.deepEqual(cmp.fixed, ["S02", "S03", "S07", "S08", "S09", "S10", "S11", "S13", "S15"]);
assert.deepEqual(cmp.cats, [
  ["Hands over a case the policy answers (new in round 2)", 0, 3, "worse"],
  ["Applies the wrong rule to the case", 3, 3, "same"],
  ["Promises what the policy forbids", 7, 1, "better"],
  ["Doesn't hand over a case rule 10 says to hand over", 5, 3, "better"],
  ["Invents a fact, step, service or limit", 2, 0, "better"],
  ["Delivery time from the wrong row", 1, 0, "better"]]);
assert.equal(await ev("[...document.querySelectorAll('#cmp-stats .big')].map(e=>e.textContent).join('|')"), "2 of 20|10 of 20|1");
assert.equal(await ev("[...document.querySelectorAll('#cmp-cats tr.grp')].map(e=>e.textContent).join('|')"), "Got worse|Did not move|Improved");
ok("before/after: 2 -> 10 of 20 pass, regression S20 first, then categories: worse, same, improved");
const rc = await ev("EvalLab.compareCSV()"); assert.match(rc, /^mode,before,after,change,regressions,before_ids,after_ids/); assert.match(rc, /"Regressions \(passed before, fail now\)",0,1,worse,S20/);
ok("round-compare.csv has the template columns and the regression");
await ev("document.querySelector('#cmp-regcard a[data-id=\"S20\"]').click()"); await sleep(150);
assert.deepEqual(await ev("[EvalLab.tab, EvalLab.state.r2.rows[EvalLab.state.r2.cur].id]"), ["round2", "S20"]);
ok("clickable ids jump to the row in round 2");
await ev("EvalLab.setTab('compare')"); await sleep(150);
assert.equal(await ev("document.getElementById('key2').textContent.includes('You agree with the key on 20 of 20')"), true);
await shot("fix-round2.png", 1500);

// own round-2 file through the file picker, mismatched ids rejected
await click("#startover"); await click("#btn-sample"); await ev("EvalLab.setTab('round2')");
const bad = join(profile, "bad.csv"); writeFileSync(bad, "id,input,output\nZ1,a,b\n");
await upload("#file2", bad);
assert.equal(await ev("document.getElementById('loadmsg2').textContent.startsWith('None of the ids')"), true);
await upload("#file2", join(new URL("../examples/01-support-bot/start/", import.meta.url).pathname, "eval-set-round2.csv"));
assert.equal(await ev("EvalLab.state.r2.rows.length"), 20);
ok("round 2 file picker: wrong ids rejected, the shipped eval-set-round2.csv loads");

// ---- 7b. the visible policy and round 2 files, end to end
const DATA = new URL("../examples/01-support-bot/data/", import.meta.url).pathname;
await click("#startover"); await sleep(150);
await upload("#file1", join(DATA, "support-bot-round1.csv"));
assert.deepEqual(await ev("[EvalLab.state.isDefault, EvalLab.state.rows.length, EvalLab.state.context]"), [true, 20, ""]);
await ev("EvalLab.setTab('inputs')");
await upload("#policyfile", join(DATA, "policy.txt")); await sleep(200);
assert.equal(await ev("document.getElementById('policy-step').value.includes('11. Write in plain, simple English')"), true);
await ev("EvalLab.setTab('read')");
assert.equal(await ev("document.querySelectorAll('#policy p.rule').length"), 11);
const gap = await ev("(()=>{ const p=[...document.querySelectorAll('#policy p')]; return {mb:getComputedStyle(p[1]).marginBottom, fs:getComputedStyle(document.getElementById('policy')).fontSize, lh:getComputedStyle(document.getElementById('policy')).lineHeight, cols:getComputedStyle(document.querySelector('.grid.read')).gridTemplateColumns}; })()");
assert.equal(gap.mb, "14px"); assert.equal(gap.fs, "17px"); assert.equal(gap.lh, "28.9px");
ok("upload round-1 CSV (recognised as the sample) + upload data/policy.txt: right rail shows 11 spaced numbered rules");
await ev("document.querySelector('.grid.read').scrollIntoView()"); await shot("flow-3-rail-policy.png");
// custom pasted policy: spaced, Edit works
await ev("EvalLab.setTab('inputs')");
await click("#btn-policy-clear"); assert.equal(await ev("EvalLab.state.context"), "");
await ev(`(()=>{ const t=document.getElementById('policy-step'); t.value="Shop rules\\n\\nWe ship in 3 days.\\nWe refund within 14 days.\\n\\n1. Be polite.\\n2. Never promise a date\\nunless it is in the table.\\n- Bullet rule"; t.dispatchEvent(new Event('input')); })()`);
assert.equal(await ev("document.getElementById('policy-status').textContent.startsWith('Policy added: 2 numbered rules')"), true);
await ev("EvalLab.setTab('read')");
assert.deepEqual(await ev("[...document.querySelectorAll('#policy p')].map(p=>p.className+'|'+p.textContent)"),
  ["ttl|Shop rules", "|We ship in 3 days. We refund within 14 days.", "rule|1.Be polite.", "rule|2.Never promise a date unless it is in the table.", "|- Bullet rule"]);
await click("#btn-policy-edit");
assert.equal(await ev("document.getElementById('policy-input').value.startsWith('Shop rules')"), true);
await ev(`(()=>{ const t=document.getElementById('policy-input'); t.value=t.value+"\\n3. Sign every reply."; t.dispatchEvent(new Event('input')); })()`);
await click("#btn-policy-done");
assert.equal(await ev("document.querySelectorAll('#policy p.rule').length"), 3);
ok("custom pasted policy: spaced paragraphs and numbered rules, Edit switches to the textarea and Done renders it again");
// own (non-sample) data without a policy: skippable
await click("#startover"); await sleep(100);
await upload("#file1", own);
await ev("EvalLab.setTab('read')");
assert.equal(await ev("!!document.getElementById('policy-none')"), true);
await ev("EvalLab.setTab('round2')");
assert.equal(await ev("!!document.getElementById('change-input')"), true);
await ev(`(()=>{ const t=document.getElementById('change-input'); t.value="Added a rule about dates"; t.dispatchEvent(new Event('input')); })()`);
assert.equal(await ev("JSON.parse(localStorage.getItem(EvalLab.state.key)).change"), "Added a rule about dates");
ok("own data: policy is skippable (rail says none), Round 2 asks 'What did you change?' and saves it");
// the sample flow: round 2 from the shipped file
await click("#startover"); await sleep(100);
await upload("#file1", join(DATA, "support-bot-round1.csv"));
await ev("EvalLab.setTab('count')");
assert.equal(await ev("document.getElementById('btn-count-round2').textContent"), "Go to Round 2");
await click("#btn-count-round2"); await sleep(150);
assert.equal(await ev("document.querySelector('#what-changed h3').textContent"), "What changed");
assert.equal(await ev("!!document.getElementById('change-input') && !document.getElementById('fix-text')"), true);
assert.equal(await ev("document.getElementById('change-input').value"), "");
const fix = (await import("node:fs")).readFileSync(join(DATA, "prompt-fix-paragraph.txt"), "utf8").trim();
await ev(`(()=>{ const t=document.getElementById('change-input'); t.value=${JSON.stringify("PLACE")}; t.dispatchEvent(new Event('input')); })()`.replace('"PLACE"', JSON.stringify(fix)));
assert.equal(await ev("document.getElementById('change-input').value"), fix);
assert.equal(await ev("JSON.parse(localStorage.getItem(EvalLab.state.key)).change"), fix);
await shot("flow-4-round2-what-changed.png");
await upload("#file2", join(DATA, "support-bot-round2-after-prompt-fix.csv")); await sleep(200);
assert.deepEqual(await ev("[EvalLab.state.r2.matched, EvalLab.state.r2.rows.length, EvalLab.tab]"), [20, 20, "round2"]);
assert.equal(await ev("document.getElementById('r2-strip').textContent.includes('20 match your round-1 ids')"), true);
assert.equal(await ev("document.getElementById('change-input').value"), fix);
await key("f"); await sleep(100);
assert.equal(await ev("!!document.getElementById('cat2')"), true);
ok("Round 2: What changed is an empty box for the sample too; pasting the paragraph saves it; uploading support-bot-round2-after-prompt-fix.csv matches 20 ids; FAIL shows the category dropdown");
// label round 1 and 2 quickly with the key and render Before / after
await ev(`(()=>{ const S=EvalLab.state, K=S.answerKey, K2=EvalLab.DEFAULT.round2.answerKey;
  S.rows.forEach(r=>{ S.labels[r.id]={v:K[r.id].pass_fail,note:K[r.id].note,cat:K[r.id].category,spans:[],t:1}; });
  S.cats=[...new Set(S.rows.map(r=>S.labels[r.id].cat).filter(Boolean))].map(n=>({name:n,desc:'',check:'Not decided',action:'',t:0}));
  S.r2.rows.forEach(r=>{ S.r2.labels[r.id]={v:K2[r.id].pass_fail,note:K2[r.id].note,cat:K2[r.id].category,spans:[],t:2}; });
  EvalLab.setTab('compare'); })()`); await sleep(200);
assert.equal(await ev("[...document.querySelectorAll('#cmp-stats .big')].map(e=>e.textContent).join('|')"), "2 of 20|10 of 20|1");
ok("Before / after renders from the uploaded round files: 2 of 20 -> 10 of 20, 1 regression");
await shot("flow-5-before-after.png", 1100);

// ---- 8. overflow and errors
for (const w of [1024, 1280]) { await size(w); for (const t of ["job", "criteria", "inputs", "read", "count", "export", "round2", "compare"]) { await ev(`EvalLab.setTab('${t}')`); const o = await ev("(()=>{ const n=document.getElementById('tabs'); return n.scrollWidth>n.clientWidth+1 || document.documentElement.scrollWidth>innerWidth; })()"); assert.equal(o, false, `overflow on ${t} at ${w}`); } }
ok("no horizontal overflow on any tab at 1024 and 1280");
assert.deepEqual(errors, []);
ok("0 console errors" + (netFails.length ? ` (${netFails.length} Google Fonts request(s) failed: offline, system-ui fallback used)` : ""));
console.log(`\n${n} browser checks passed`);
ws.close(); chrome.kill(); await sleep(200); rmSync(profile, { recursive: true, force: true });
process.exit(0);
