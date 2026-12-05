// GoBabyGo Onshape page-side helpers. Skill copy of scratchpad l32/serve/helpers.js + l33/serve/l33.js (the newest of 12 per-lane copies, l14..l33).
// Load: in the Onshape tab (javascript_tool), set the ids FIRST if they differ from the r5c-x defaults, then eval this file's text:
//   window.LANE = 'l48';   // REQUIRED: the governor refuses every call without a lane name
//   window.D = '<did>'; window.W = '<wid>'; window.FS1 = '<feature studio eid>'; window.PS1 = '<part studio eid>'; window.LBPORT = 4432;
//   eval(await fetch('http://127.0.0.1:4432/f/helpers.js').then(r => r.text()))      // helpers.js copied into the serve dir
// EVERY Onshape REST call goes through gfetch() -> the shared governor in the loopback server (scripts/osh/governor.py, state in
// <cache>/gbg-onshape): 6/min + 60/h for ALL lanes together, a per-lane budget, a JSONL log, a global STOP (any 429: Retry-After +
// margin; any 5xx: 30 min) that refuses every call with NO retries, one Part Studio regen at a time (regen mutex), and a push gate
// (pushFS needs an MCP test_feature pass, and for FS1 a scratch build pass, recorded for the SAME sha256). Governor unreachable =
// refused (fail closed). Never call fetch() on an Onshape URL directly. Self-test: node scripts/osh/selftest_governor.js
// Any call that can run past ~40 s (a push that regenerates, an export, a feature update): run it as bg('<name>', () => ...) and wait
// for <serve dir>/<name>.json with scripts/osh/wait_result.sh in the BACKGROUND -- never poll it with setTimeout model turns.
window.D = window.D || '3dffc9f60676d33d64824a88'; window.W = window.W || '87ff4ead6b299bf583000662';   // r5c-x: doc GbG_chair_forth, branch sidepads-r5c-x
window.FS1 = window.FS1 || '7b16bad691ee16741c16ac96'; window.PS1 = window.PS1 || '1c89007ad952836e45a389e2'; window.CARPS = window.CARPS || 'd305c538e4409422fdf714b4';
window.LB = 'http://127.0.0.1:' + (window.LBPORT || 4432);
window.xsrf = document.cookie.split('; ').find(c=>c.startsWith('XSRF-TOKEN=')).slice(11);
// ---- API governor client (2026-11-29, after the account-wide 429 of 28-29 Nov) ----
window.LANE = window.LANE || '';
window.now = window.now || (() => Date.now());                              // injectable clock (self-test uses a fake one)
window.sleep = window.sleep || ((ms) => new Promise(r => setTimeout(r, ms)));
window._rawFetch = window._rawFetch || window.fetch.bind(window);          // the ONLY raw fetch: gfetch (Onshape) and lbFetch (loopback)
window.lbFetch = (p, init) => _rawFetch(LB + p, init);
window.gov = async (op, body) => { let r;
 try { r = await lbFetch('/gov/' + op, {method: 'POST', headers: {'Content-Type': 'text/plain'}, body: JSON.stringify(Object.assign({lane: LANE, now: now() / 1000}, body || {}))}); }
 catch (e) { throw new Error('GOVERNOR UNREACHABLE at ' + LB + ' (' + e + '): refused, no Onshape call made'); }
 if (r.status != 200) throw new Error('GOVERNOR HTTP ' + r.status + ' on ' + op + ': refused (' + (await r.text()).slice(0, 200) + ')');
 return r.json(); };
// path class for the log, the per-class caps and the budget table (references/api-budget.md)
window.pathClass = (m, p) => { p = p.split('?')[0];
 const t = [[/\/featurestudios\/.*\/featurespecs$/, 'fs.specs'], [/\/featurestudios\//, m == 'GET' ? 'fs.read' : 'fs.push'], [/\/partstudios\/.*\/featurescript$/, 'featurescript'],
  [/\/partstudios\/.*\/features(\/|$)/, 'features.' + m.toLowerCase()], [/\/partstudios\/.*\/translations$/, 'translation.start'], [/\/translations\//, 'translation.get'],
  [/\/partstudios\/.*\/stl/, 'stl'], [/\/parts\//, 'parts'], [/\/documents\/.*\/elements/, 'elements'], [/\/externaldata\//, 'externaldata'],
  [/\/copyelement\//, 'copyelement'], [/\/metadata\//, 'metadata.' + m.toLowerCase()], [/\/assemblies\//, 'assembly'], [/\/documents\//, 'documents']];
 for (const [re, c] of t) if (re.test(p)) return c; return 'other'; };
window.pathShape = (p) => p.split('?')[0].replace(/[0-9a-f]{24}/g, ':id');
// gfetch(url, init) -> Response. acquire a token from the governor (waits out a throttle up to GOV_MAXWAIT_S, refuses on STOP / budget /
// no lane / unreachable), make the call, report status + ms. A 429 or 5xx: the governor sets STOP and gfetch throws. NO retries.
window.GOV_MAXWAIT_S = window.GOV_MAXWAIT_S || 900;
window.gfetch = async (u, init) => { init = init || {}; const m = (init.method || 'GET').toUpperCase(); const p = String(u).replace(/^https:\/\/cad\.onshape\.com/, '');
 if (!p.startsWith('/api/')) throw new Error('gfetch: not an Onshape /api/ path: ' + p);
 const cls = pathClass(m, p), shape = pathShape(p); let waited = 0, g;
 for (;;) { g = await gov('acquire', {method: m, cls, path: shape}); if (g.ok) break;
  if (g.reason == 'throttle' && waited + g.wait_s <= GOV_MAXWAIT_S) { await sleep(g.wait_s * 1000); waited += g.wait_s; continue; }
  if (g.reason == 'stop') window.STOP = g.stop;
  throw new Error('REFUSED by governor (' + g.reason + '): ' + g.why); }
 const t0 = now(); let r = null, st = 0, ra = null, nerr = null;
 try { r = await _rawFetch(u, init); st = r.status; ra = r.headers.get('retry-after'); } catch (e) { nerr = e; }
 const rep = await gov('report', {id: g.id, method: m, cls, path: shape, status: st, ms: Math.round(now() - t0), retry_after: ra});
 if (rep.stop) { window.STOP = rep.stop; throw new Error('STOP: HTTP ' + st + ' on ' + m + ' ' + cls + (ra ? ' retry-after ' + ra : '') + '; governor STOP until ' + new Date(rep.stop.until * 1000).toISOString() + '. Stop Onshape work, commit, tell the lead. No retries.'); }
 if (nerr) throw new Error('network error on ' + m + ' ' + cls + ': ' + nerr);
 return r; };
window.api = async (m,u,b) => { const r = await gfetch(u,{method:m,headers:{'Content-Type':'application/json','Accept':'application/json','X-XSRF-TOKEN':xsrf},body:b?JSON.stringify(b):undefined}); const t = await r.text(); let j; try{j=JSON.parse(t)}catch(e){j=t} return [r.status,j]; };
window.sha256 = async (txt) => Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(txt)))).map(b => b.toString(16).padStart(2, '0')).join('');
// regen mutex: ONE Part Studio regen in flight across all agents. Re-entrant for this page. Released by settle() (its verdict) or by the
// governor's timeout (regen_lock_timeout_s). A failed op that started no regen releases it at once; a STOP keeps it (the regen may run on).
window.REGEN = window.REGEN || {holder: 'p' + Math.random().toString(36).slice(2, 10)};
window.regenLock = async (el, op) => { const g = await gov('lock', {holder: REGEN.holder, el, op}); if (!g.ok) throw new Error('REGEN LOCK refused: ' + g.why); REGEN.el = el; return g; };
window.regenUnlock = async (verdict) => gov('unlock', {holder: REGEN.holder, verdict: String(verdict).slice(0, 300)});
window.regenOp = async (el, op, fn) => { await regenLock(el, op); try { return await fn(); } catch (e) { if (!/STOP/.test(String(e))) await regenUnlock(op + ' failed: ' + e).catch(() => {}); throw e; } };
// pushFS(eid, name): the push GATE first (no Onshape call): the governor hashes <serve dir>/<name>, compares it with the sha256 of the text
// this page will send, and needs an MCP test_feature pass recorded for that hash (governor.py record mcp), plus, when eid == FS1, a scratch
// build pass (postPush OK on the scratch push of the SAME bytes records it). Then the regen lock, then GET + POST + featurespecs (3 calls).
// Before an FS1 push the live FS1 text is saved to <serve dir>/fs1_before_<hash8>.fs and recorded as 'revert' (so the 2-min revert passes the gate).
window.pushFS = async (eid, name) => { const code = await lbFetch('/f/' + name).then(r => { if (r.status != 200) throw new Error('loopback has no ' + name); return r.text(); });
 const hash = await sha256(code), role = eid == FS1 ? 'fs1' : 'scratch';
 const gt = await gov('gate', {name, hash, role}); if (!gt.ok) throw new Error('PUSH GATE refused ' + name + ' (' + hash.slice(0, 12) + ') as ' + role + ': ' + gt.why);
 return regenOp(eid, 'pushFS ' + name, async () => {
  const [s0, cur] = await api('GET', `/api/featurestudios/d/${D}/w/${W}/e/${eid}`); if (s0 != 200) throw new Error('FS read HTTP ' + s0);
  if (role == 'fs1' && typeof cur.contents == 'string') { const bh = await sha256(cur.contents), bn = 'fs1_before_' + bh.slice(0, 8) + '.fs';
   if (bh != hash) { await putTxt(bn, cur.contents); await gov('record', {kind: 'revert', hash: bh, name: bn}); } }
  const [s1, r] = await api('POST', `/api/featurestudios/d/${D}/w/${W}/e/${eid}`, {contents: code, serializationVersion: cur.serializationVersion, sourceMicroversion: cur.sourceMicroversion, rejectMicroversionSkew:false});
  if (s1 != 200) throw new Error('push HTTP ' + s1 + ': ' + JSON.stringify(r).slice(0, 300));
  const [s2, sp] = await api('GET', `/api/featurestudios/d/${D}/w/${W}/e/${eid}/featurespecs`);
  window.LASTPUSH = {eid, name, hash, role};
  return [code.length, s0, s1, r.sourceMicroversion || JSON.stringify(r).slice(0,300), s2, (sp.featureSpecs||[]).length, 'sha ' + hash.slice(0, 12), 'regen lock held: settle() releases it']; }); };
window.parts = async (e) => { const [s, p] = await api('GET', `/api/parts/d/${D}/w/${W}/e/${e}`); return Array.isArray(p) ? p : [s, p]; };
window.exportStl = async (eid, fname) => { const r = await gfetch(`/api/partstudios/d/${D}/w/${W}/e/${eid}/stl?mode=binary&grouping=false&units=meter&angleTolerance=0.04363323129985824&chordTolerance=0.00002&minFacetWidth=0.0001`, {headers:{'Accept':'application/vnd.onshape.v1+octet-stream'}});
 const b = await r.arrayBuffer(); const p = await lbFetch('/put/' + fname, {method:'POST', body: b}); return [r.status, r.headers.get('content-type'), b.byteLength, await p.text()]; };
window.trStart = async (eid) => { const p = await parts(eid); const ids = p.map(x=>x.partId);
 const [s, t] = await api('POST', `/api/partstudios/d/${D}/w/${W}/e/${eid}/translations`, {formatName:'STL', storeInDocument:false, grouping:false, partIds: ids.join(','), units:'millimeter', mode:'text', resolution:'fine'});
 return [s, t.id || JSON.stringify(t).slice(0,200), ids.length]; };
window.trGet = async (tid, fname) => { const [s, t] = await api('GET', `/api/translations/${tid}`); if (t.requestState !== 'DONE') return [t.requestState, t.failureReason];
 const fid = t.resultExternalDataIds[0]; const r = await gfetch(`/api/documents/d/${D}/externaldata/${fid}`); const b = await r.arrayBuffer();
 const p = await lbFetch('/put/' + fname, {method:'POST', body: b}); return ['DONE', r.status, b.byteLength, await p.text()]; };
window.copyEl = async (src, nm) => regenOp(src, 'copyEl ' + nm, async () => { const [s, r] = await api('POST', `/api/elements/copyelement/${D}/workspace/${W}`, {documentIdSource: D, workspaceIdSource: W, elementIdSource: src, isWorkspace: true});
 if (s != 200) return [s, JSON.stringify(r).slice(0,300)]; const eid = r.id || r.elementId;
 const [s2, md] = await api('GET', `/api/metadata/d/${D}/w/${W}/e/${eid}`); const pid = (md.properties||[]).find(p=>p.name=='Name').propertyId;
 const [s3] = await api('POST', `/api/metadata/d/${D}/w/${W}/e/${eid}`, {properties:[{propertyId: pid, value: nm}]}); return [s, eid, s2, s3, 'regen lock held: settle(' + eid + ') releases it']; });
window.elMv = async (eid) => { const [s, els] = await api('GET', `/api/documents/d/${D}/w/${W}/elements?elementId=${eid}`); return els[0].microversionId; };
window.enumP = (pid, en, v) => ({type:145, typeName:'BTMParameterEnum', message:{enumName: en, value: v, namespace: '', parameterId: pid}});
window.boolP = (pid, v) => ({type:144, typeName:'BTMParameterBoolean', message:{value: v, parameterId: pid}});
window.kitParams = (o) => { const d = Object.assign({side:'BOTH', arm:'LONG', kit:'LOW', padPos:'LOWER', depth:'D1', tilt:'T0', rArm:'LONG', rKit:'LOW', rPadPos:'LOWER', rDepth:'D1', rTilt:'T0', pins:'PINS', foam:'F20', cushion:true, carbon:true, engrave:true, checkSet:'OFF'}, o||{});
 const E = {side:'SidePadSide', arm:'SidePadArm', kit:'SidePadKit', padPos:'SidePadPadPos', depth:'SidePadDepth', tilt:'SidePadTilt', rArm:'SidePadArm', rKit:'SidePadKit', rPadPos:'SidePadPadPos', rDepth:'SidePadDepth', rTilt:'SidePadTilt', pins:'XPins', foam:'SidePadFoam', checkSet:'XCheck'};
 return Object.keys(d).map(k => E[k] ? enumP(k, E[k], d[k]) : boolP(k, d[k])); };
window.setFeat = async (ps, fid, ftype, nm, nsEl, params, suppressed) => { await regenLock(ps, 'setFeat'); const mv = await elMv(nsEl);
 const body = {feature:{type:134, typeName:'BTMFeature', message:{featureType: ftype, featureId: fid, name: nm, namespace: `e${nsEl}::m${mv}`, suppressed: !!suppressed, parameters: params}}};
 const [s, r] = await api('POST', `/api/partstudios/d/${D}/w/${W}/e/${ps}/features/featureid/${fid}`, body); return [s, mv, JSON.stringify(r).slice(0, 400)]; };
window.addFeat = async (ps, ftype, nm, nsEl, params, suppressed) => { await regenLock(ps, 'addFeat'); const mv = await elMv(nsEl);
 const body = {feature:{type:134, typeName:'BTMFeature', message:{featureType: ftype, name: nm, namespace: `e${nsEl}::m${mv}`, suppressed: !!suppressed, parameters: params}}};
 const [s, r] = await api('POST', `/api/partstudios/d/${D}/w/${W}/e/${ps}/features`, body); return [s, mv, (r.feature && r.feature.message && r.feature.message.featureId) || JSON.stringify(r).slice(0, 400)]; };
window.rpt = async (ps) => { const p = await parts(ps); if (!Array.isArray(p)) return p; return p.filter(x=>/^RPT\d+ /.test(x.name)).map(x=>{const m=x.name.match(/^RPT(\d+) ([\s\S]*)$/); return [+m[1], m[2]];}).sort((a,b)=>a[0]-b[0]).map(x=>x[1]).join(''); };
window.putTxt = async (fname, txt) => (await lbFetch('/put/' + fname, {method:'POST', body: txt})).text();

window.addFeat2 = async (ps, ftype, nm, nsEl, paramsFn, suppressed) => { await regenLock(ps, 'addFeat2'); const mv = await elMv(nsEl); const ns = `e${nsEl}::m${mv}`; const params = paramsFn(ns);
 const body = {feature:{type:134, typeName:'BTMFeature', message:{featureType: ftype, name: nm, namespace: ns, suppressed: !!suppressed, parameters: params}}};
 const [s, r] = await api('POST', `/api/partstudios/d/${D}/w/${W}/e/${ps}/features`, body); return [s, mv, (r.feature && r.feature.message && r.feature.message.featureId) || JSON.stringify(r).slice(0, 400)]; };
window.kitP = (o) => (ns) => kitParams(o).map(p => { if (p.typeName=='BTMParameterEnum') p.message.namespace = ns; return p; });
window.updFeat = async (ps, fid, ftype, nm, nsEl, paramsFn, suppressed) => { await regenLock(ps, 'updFeat'); const mv = await elMv(nsEl); const ns = `e${nsEl}::m${mv}`;
 const body = {feature:{type:134, typeName:'BTMFeature', message:{featureType: ftype, featureId: fid, name: nm, namespace: ns, suppressed: !!suppressed, parameters: paramsFn(ns)}}};
 const t0 = Date.now(); const [s, r] = await api('POST', `/api/partstudios/d/${D}/w/${W}/e/${ps}/features/featureid/${fid}`, body); return [s, mv, (Date.now()-t0)/1000, JSON.stringify(r).slice(0, 300)]; };
window.trStartF = async (eid, keep) => { const p = await parts(eid); const ids = p.filter(x => keep(x.name)).map(x=>x.partId);
 const [s, t] = await api('POST', `/api/partstudios/d/${D}/w/${W}/e/${eid}/translations`, {formatName:'STL', storeInDocument:false, grouping:false, partIds: ids.join(','), units:'millimeter', mode:'text', resolution:'fine'});
 return [s, t.id || JSON.stringify(t).slice(0,200), ids.length]; };
// lane 29: re-point a custom feature of Part Studio `ps` to Feature Studio nsEl's current microversion, parameters kept (optionally overridden)
window.featOf = async (ps, fid) => { const [s, f] = await api('GET', `/api/partstudios/d/${D}/w/${W}/e/${ps}/features`); return f.features.find(x => x.message.featureId == fid); };
window.repoint = async (ps, fid, nsEl, over) => { await regenLock(ps, 'repoint'); const ft = await featOf(ps, fid); const mv = await elMv(nsEl); const ns = `e${nsEl}::m${mv}`;
 ft.message.namespace = ns; for (const p of ft.message.parameters) { if (p.typeName == 'BTMParameterEnum') p.message.namespace = ns; if (over && over[p.message.parameterId] !== undefined) p.message.value = over[p.message.parameterId]; }
 const t0 = Date.now(); const [s, r] = await api('POST', `/api/partstudios/d/${D}/w/${W}/e/${ps}/features/featureid/${fid}`, {feature: ft});
 return [s, mv, (Date.now() - t0) / 1000, JSON.stringify(r).slice(0, 200)]; };
window.kitMsg = async (ps) => { const [s, r] = await api('GET', `/api/partstudios/d/${D}/w/${W}/e/${ps}/featurescript`.replace('/featurescript','/features')); return s; };
window.fsVar = async (ps, names) => { const code = `function(context is Context, queries) { var o = {}; for (var n in ${JSON.stringify(names)}) { try silent { o[n] = getVariable(context, n); } } return o; }`;
 const [s, r] = await api('POST', `/api/partstudios/d/${D}/w/${W}/e/${ps}/featurescript`, {script: code, queries: []}); return [s, r]; };
window.SFS = window.SFS || 'ca56901159a29ff8a4ecb2d6';   // lane 32 scratch Feature Studio (set yours)
// lane 32: long calls run in the background (bg) and post their result to the loopback sink. (The page-local 429 STOP is replaced by
// the governor's global STOP: window.STOP only mirrors it for display.)
window.STOP = false;
window.R = window.R || {};
window.bg = (name, fn) => { R[name] = {state:'running', t0: Date.now()}; fn().then(v => { R[name] = {state:'done', s:(Date.now()-R[name].t0)/1000, v}; return putTxt(name + '.json', JSON.stringify(R[name])); }).catch(e => { R[name] = {state:'error', e:String(e)}; putTxt(name + '.json', JSON.stringify(R[name])); }); return 'bg ' + name; };
// lane 33 helpers (on top of l32 helpers.js). Long calls: bg(name, fn) -> result in serve/<name>.json via the sink.
// fsStates(featureStates) -> {featureId: 'OK'|'WARNING'|'ERROR'|'INFO'}. The REST API returns featureStates as an ARRAY of
// {key: featureId, value: {featureStatus}} (lane 47; value may also be wrapped as value.message). A map {fid: {featureStatus}} is
// accepted too. Until lane 47 this was read as a map only, so every status was undefined and psStatus().bad was ALWAYS empty.
// An entry whose status can't be read maps to 'UNREADABLE' (never silently OK). Self-test: node scripts/osh/selftest_featurestates.js
window.fsStates = (fsx) => { const st = {}; if (fsx == null) return st;
 const stOf = (v) => (v && (v.featureStatus || (v.message && v.message.featureStatus))) || 'UNREADABLE';
 if (Array.isArray(fsx)) { for (const e of fsx) { const k = e && (e.key != null ? e.key : (e.message && e.message.key)); if (k != null) st[k] = stOf(e.value !== undefined ? e.value : (e.message && e.message.value)); } }
 else if (typeof fsx == 'object') { for (const [k, v] of Object.entries(fsx)) st[k] = stOf(v); }
 return st; };
window.featList = async (ps) => { const [s, f] = await api('GET', `/api/partstudios/d/${D}/w/${W}/e/${ps}/features`);
 if (s != 200) return [s, JSON.stringify(f).slice(0, 300)];
 const st = fsStates(f.featureStates);
 return [s, f.features.map(x => ({id: x.message.featureId, name: x.message.name, type: x.message.featureType, ns: x.message.namespace, sup: x.message.suppressed, st: st[x.message.featureId]})), f, st]; };
// re-add every feature of `ps` whose namespace points at Feature Studio `fromEl`, from Feature Studio `toEl` (params kept), in order
window.repointAll = async (ps, fromEl, toEl) => { await regenLock(ps, 'repointAll'); const [s, list, raw] = await featList(ps); if (s != 200) return [s, list];
 const mv = await elMv(toEl); const ns = `e${toEl}::m${mv}`; const out = [];
 for (const ft of raw.features) { if (!(ft.message.namespace || '').startsWith('e' + fromEl)) continue;
  const fid = ft.message.featureId; const t0 = Date.now();
  const [sd] = await api('DELETE', `/api/partstudios/d/${D}/w/${W}/e/${ps}/features/featureid/${fid}`);
  ft.message.namespace = ns; delete ft.message.featureId; for (const p of ft.message.parameters) { if (p.typeName == 'BTMParameterEnum') p.message.namespace = ns; }
  const [sa, r] = await api('POST', `/api/partstudios/d/${D}/w/${W}/e/${ps}/features`, {feature: ft});
  out.push([ft.message.name, fid, sd, sa, (r.feature && r.feature.message.featureId) || JSON.stringify(r).slice(0, 200), r.featureState && r.featureState.featureStatus, (Date.now() - t0) / 1000]); }
 return out; };
// (lane 33 named this window.status, which is the DOM's string-typed window.status: renamed)
window.psStatus = async (ps) => { const [s, list] = await featList(ps); if (s != 200) return [s, list]; const p = await parts(ps); return Object.assign(classifyStates(list), {parts: Array.isArray(p) ? p.length : p}); };
// classifyStates(featList rows): errors = ERROR or UNREADABLE; warnings = WARNING; missing = an unsuppressed feature with no state
// entry (could not look: never OK). bad = all three. INFO and OK pass. Suppressed features are skipped.
window.classifyStates = (list) => { const row = x => [x.name, x.id, x.type, x.st, x.sup], act = list.filter(x => !x.sup);
 const errors = act.filter(x => x.st == 'ERROR' || x.st == 'UNREADABLE').map(row), warnings = act.filter(x => x.st == 'WARNING').map(row), missing = act.filter(x => x.st === undefined).map(row);
 return {bad: errors.concat(warnings, missing), errors, warnings, missing, n: list.length}; };


// ---- skill additions (settle / specs / signedIn / postPush: node self-tested, not yet run in the browser: verify on first use) ----
// settle(ps, want, opts): NO polling. ONE wait sized by the expected regen time (governor config regen_expected_s: PS1 600 s, scratch /
// default 300 s; opts.expected_s overrides), then at most 5 part-count checks (each ONE /parts GET through the bucket; /parts blocks while
// a regen runs) at growing gaps 60, 120, 240, 480 s (opts.first_gap_s). Done when count == want (want null: any readable list).
// The verdict releases the regen lock. A STOP mid-settle keeps the lock (the regen may still run; the lock times out).
// Run as bg('settle_x', () => settle(PS1, 45)) -> serve/settle_x.json; wait with wait_result.sh settle_x. Then postPush.
window.settle = async (ps, want, opts) => { opts = opts || {}; const t0 = now();
 const e = await gov('expected', {el: ps}); const exp = opts.expected_s || e.expected_s, maxc = e.max_checks || 5;
 await sleep(exp * 1000); let gap = opts.first_gap_s || 60, n = null, checks = 0, ok = false;
 while (checks < maxc) { const p = await parts(ps); checks++; n = Array.isArray(p) ? p.length : null;
  ok = n != null && (want == null || n == want); if (ok || checks >= maxc) break; await sleep(gap * 1000); gap *= 2; }
 const verdict = ok ? 'OK parts ' + n : 'FAIL: parts ' + JSON.stringify(n) + ' != ' + want + ' after ' + checks + ' checks';
 await regenUnlock('settle ' + verdict);
 return {ok, verdict, s: (now() - t0) / 1000, parts: n, checks, expected_s: exp}; };
// specs(eid): number of feature specs a Feature Studio exports (a compile failure gives 0 -> 0 parts -> broken review assembly).
window.specs = async (eid) => { const [s, sp] = await api('GET', `/api/featurestudios/d/${D}/w/${W}/e/${eid}/featurespecs`); return s == 200 ? (sp.featureSpecs || []).length : [s, sp]; };
// signedIn(): true when the tab's session can read the document (run first in every lane; false / 401 / 403 = ask the owner to sign in).
window.signedIn = async () => { try { const [s] = await api('GET', `/api/documents/${D}`); return s == 200 ? true : s; } catch (e) { return String(e); } };
// fsVarMap(fsVar result) -> {name: value} from the BTFSValueMap the /featurescript call returns
// (result.message.value[] of BTFSValueMapEntry {message: {key: {message: {value}}, value: {message: {value}}}}). null = unreadable.
// The kit sets gbgKitErr ONLY when it fails (absent key = no error). Until 2026-11-28 postPush tested a regex,
// /gbgKitErr[^}]*value"?\s*:\s*"[^"]+/, that can't cross the '}}' between key and value in this shape: kitErr was always false.
window.fsVarMap = (r) => { const v = r && (r.result !== undefined ? r.result : r); const ents = v && v.message && v.message.value; if (!Array.isArray(ents)) return null;
 const m = {}; for (const e of ents) { const em = (e && e.message) || e || {}; const k = em.key && (em.key.message ? em.key.message.value : em.key.value);
  if (k != null) m[k] = em.value && (em.value.message ? em.value.message.value : em.value.value); } return m; };
// postPush(ps, fsEl, wantParts): the MANDATORY check after every FS push (lead, 2026-11-26). ok needs ALL of:
//   specs(FS) == 2; the part count == wantParts; the feature states read (ONE /features GET) with NO feature in ERROR (or with an
//   unreadable / missing state); and no gbgKitErr text (read structurally by fsVarMap; ONE fsVar read, ~0.7 s; /featurescript
//   is 429-prone: ONE read per push). WARNINGs are listed separately and do not fail on their own: a kit failure shows ONLY as a
//   WARNING, which is why the kitErr text is the kit test. `verdict` is the one line to read: 'FAIL: ...' or 'OK ...'.
// Before lane 47 the state read was broken (map-only parser, the API returns an array), so a wing feature in ERROR passed.
// Negative control: node scripts/osh/selftest_featurestates.js. Run it as bg('post_a', () => postPush(PS1, FS1, 45)).
window.postPush = async (ps, fsEl, wantParts) => { const sp = await specs(fsEl); const p = await parts(ps); const n = Array.isArray(p) ? p.length : p;
  const [fs, list] = await featList(ps); const cls = fs == 200 ? classifyStates(list) : null;
  const [s, r] = await fsVar(ps, ['gbgKitErr', 'gbgSkipped']); const txt = s == 200 ? JSON.stringify(r.result || r).slice(0, 2000) : 'fsVar ' + s;
  const vm = s == 200 ? fsVarMap(r) : null; const kitErr = !!(vm && typeof vm.gbgKitErr == 'string' && vm.gbgKitErr.length);
  const fail = [];
  if (sp != 2) fail.push('specs ' + JSON.stringify(sp) + ' != 2');
  if (n != wantParts) fail.push('parts ' + JSON.stringify(n) + ' != ' + wantParts);
  if (!cls) fail.push('feature states unreadable: /features ' + fs);
  else { if (cls.errors.length) fail.push(cls.errors.length + ' feature(s) in ERROR: ' + cls.errors.map(x => x[0] + ' (' + x[1] + ' ' + x[3] + ')').join(', '));
   if (cls.missing.length) fail.push(cls.missing.length + ' feature(s) with no state (could not look): ' + cls.missing.map(x => x[0]).join(', ')); }
  if (s != 200) fail.push('fsVar ' + s); else if (!vm) fail.push('fsVar result unreadable (not a BTFSValueMap)'); else if (kitErr) fail.push('gbgKitErr: ' + vm.gbgKitErr.slice(-300));
  const warn = cls ? cls.warnings : [];
  const verdict = fail.length ? 'FAIL: ' + fail.join('; ') : 'OK' + (warn.length ? ' with ' + warn.length + ' WARNING(s): ' + warn.map(x => x[0]).join(', ') : '');
  if (fail.length && typeof console != 'undefined') console.error('postPush ' + verdict);
  let rec = null; const LP = window.LASTPUSH;   // a scratch push that built clean: record it, so the SAME bytes may go to FS1
  if (!fail.length && LP && LP.role == 'scratch' && LP.eid == fsEl) rec = await gov('record', {kind: 'scratch', hash: LP.hash, name: LP.name, verdict});
  return {ok: fail.length == 0, verdict, fail, specs: sp, parts: n, want: wantParts, errors: cls ? cls.errors : null, warnings: warn, missing: cls ? cls.missing : null, kitErr, skipped: vm ? vm.gbgSkipped : undefined, vars: txt, scratchRecorded: rec && rec.ok}; };
'gbg helpers ok: lane ' + (LANE || 'UNSET (set window.LANE: every call is refused)') + ' D ' + D + ' W ' + W + ' LB ' + LB
