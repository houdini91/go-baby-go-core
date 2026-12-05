#!/usr/bin/env node
// Negative-control self-test for the featureStates parsing in helpers.js (lane 47 bug: the REST API returns featureStates as an
// ARRAY of {key, value}, the old code read it as a map only, so psStatus().bad was always [] and a feature in ERROR passed postPush).
// Loads the REAL helpers.js in a node vm with a stubbed window/document/fetch (no Onshape calls) and runs fsStates, psStatus and
// postPush on canned /features JSON of both shapes. The controls with an ERROR entry MUST come out FAIL; if any does not, exit 1.
// usage: node selftest_featurestates.js        exit 0 = every case as expected (controls red), 1 = the instrument is blind
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const SRC = fs.readFileSync(path.join(__dirname, 'helpers.js'), 'utf8');

const feats = [['F1', 'Sketch 1', 'newSketch', false], ['FWING', 'Wing', 'gbgWing', false], ['FKIT', 'Side pad kit', 'gbgSidePadKit', false], ['FSUP', 'Old kit', 'gbgSidePadKit', true]]
  .map(([id, name, type, sup]) => ({type: 134, typeName: 'BTMFeature', message: {featureId: id, name, featureType: type, namespace: '', suppressed: sup, parameters: []}}));
const asArray = (m) => Object.entries(m).map(([key, featureStatus]) => ({key, value: {typeName: 'BTFeatureState', featureStatus, inactive: false}}));
const asArrayWrapped = (m) => Object.entries(m).map(([key, featureStatus]) => ({key, value: {type: 1688, typeName: 'BTFeatureState', message: {featureStatus, inactive: false}}}));
const asMap = (m) => Object.fromEntries(Object.entries(m).map(([k, featureStatus]) => [k, {featureStatus}]));
const ALLOK = {F1: 'OK', FWING: 'OK', FKIT: 'OK', FSUP: 'OK'};
const WINGERR = {F1: 'OK', FWING: 'ERROR', FKIT: 'OK', FSUP: 'OK'};
const KITWARN = {F1: 'OK', FWING: 'OK', FKIT: 'WARNING', FSUP: 'OK'};
const NOWING = {F1: 'OK', FKIT: 'OK', FSUP: 'OK'};

// the REAL /featurescript response shape (copied from lane 35/39/47 sink files): a BTFSValueMap of BTFSValueMapEntry. The kit
// sets gbgKitErr only when it fails, so a clean push has gbgSkipped only.
const fsStr = (v) => ({type: 1422, typeName: 'BTFSValueString', message: {value: v, typeTag: ''}});
const fsVarResult = (kitErr) => ({console: '', notices: [], result: {type: 2062, typeName: 'BTFSValueMap', message: {value: [
  {type: 2077, typeName: 'BTFSValueMapEntry', message: {key: fsStr('gbgSkipped'), value: fsStr('arm root round: 1 of 3 edges could not take R1.5')}}]
  .concat(kitErr ? [{type: 2077, typeName: 'BTFSValueMapEntry', message: {key: fsStr('gbgKitErr'), value: fsStr(kitErr)}}] : [])}}});
function load(featureStates, opts) {
  opts = opts || {};
  const res = (status, body) => ({status, headers: {get: () => null}, text: async () => JSON.stringify(body), json: async () => body});
  const fetch = async (u, o) => {
    // the API governor (loopback /gov/*): grant everything here; the governor itself is tested by selftest_governor.js
    if (/\/gov\/acquire$/.test(u)) return res(200, {ok: true, id: 'x'});
    if (/\/gov\//.test(u)) return res(200, {ok: true, stop: null});
    if (/featurespecs/.test(u)) return res(200, {featureSpecs: [{}, {}]});
    if (/\/api\/parts\//.test(u)) return res(200, Array.from({length: 45}, (_, i) => ({partId: 'P' + i, name: 'p' + i})));
    if (/\/featurescript$/.test(u)) return res(200, fsVarResult(opts.kitErr));
    if (/\/features$/.test(u)) return res(200, {features: feats, featureStates, serializationVersion: '1.2.3'});
    throw new Error('selftest: unexpected fetch ' + u);
  };
  const errs = [];
  const ctx = {document: {cookie: 'XSRF-TOKEN=selftest'}, LANE: 'selftest', fetch, setTimeout, console: {error: (m) => errs.push(m), log() {}}, JSON, Object, Array, Date, Promise, Error, String};
  ctx.window = ctx; vm.createContext(ctx); vm.runInContext(SRC, ctx, {filename: 'helpers.js'});
  ctx._errs = errs; return ctx;
}

const cases = [
  // [name, featureStates, kitErr, expect ok, expect errors, expect warnings]
  ['array, all OK',                    asArray(ALLOK),         '', true,  0, 0],
  ['map, all OK',                      asMap(ALLOK),           '', true,  0, 0],
  ['CONTROL array, wing ERROR',        asArray(WINGERR),       '', false, 1, 0],
  ['CONTROL array(message), wing ERROR', asArrayWrapped(WINGERR), '', false, 1, 0],
  ['CONTROL map, wing ERROR',          asMap(WINGERR),         '', false, 1, 0],
  ['array, kit WARNING, kitErr empty', asArray(KITWARN),       '', true,  0, 1],
  ['CONTROL array, kit WARNING + kitErr', asArray(KITWARN),    'Side pad X failed at carrier: collar loft: LOFT_INVALID', false, 0, 1],
  ['CONTROL array, wing state missing', asArray(NOWING),       '', false, 0, 0],
  ['CONTROL featureStates absent',     undefined,              '', false, 0, 0],
];

(async () => {
  let bad = 0;
  // the old parser on the array shape: show it is blind (statuses all undefined -> bad [])
  const old = {}; for (const x of Object.entries(asArray(WINGERR))) old[x[0]] = x[1].featureStatus;
  console.log('old map-only parser on the array shape: ' + JSON.stringify(old) + '  -> wing ERROR invisible (the lane 47 bug)');
  const oldKit = /gbgKitErr[^}]*value"?\s*:\s*"[^"]+/.test(JSON.stringify(fsVarResult('Side pad X failed at ...')));
  console.log('old kitErr regex on the real BTFSValueMap shape with an error set: ' + oldKit + '  -> kit error invisible (sibling bug)');
  for (const [name, st, kitErr, wantOk, wantE, wantW] of cases) {
    const w = load(st, {kitErr});
    const parsed = w.fsStates ? w.fsStates(st) : '(no fsStates: pre-fix helpers)';
    const ps = await w.psStatus('PS');
    const pp = await w.postPush('PS', 'FS', 45);
    const good = pp.ok === wantOk && (pp.errors ? pp.errors.length : 0) === wantE && (pp.warnings || []).length === wantW && (wantOk || w._errs.length > 0);
    if (!good) bad++;
    console.log((good ? 'as expected ' : 'UNEXPECTED  ') + (pp.ok ? 'GREEN' : 'RED  ') + '  ' + name.padEnd(38) + ' fsStates ' + JSON.stringify(parsed) + '\n' +
      '            psStatus.bad ' + JSON.stringify(ps.bad) + '\n            postPush.verdict ' + pp.verdict);
  }
  const ctl = cases.filter(c => c[0].startsWith('CONTROL')).length;
  console.log(bad ? `SELFTEST FAIL: ${bad} case(s) not as expected` : `SELFTEST PASS: ${cases.length} cases, all ${ctl} negative controls went RED`);
  process.exit(bad ? 1 : 0);
})().catch(e => { console.log('SELFTEST CRASH ' + (e && e.stack || e)); process.exit(1); });
