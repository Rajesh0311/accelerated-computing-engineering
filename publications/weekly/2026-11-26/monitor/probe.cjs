// Targeted synthetic development probes. Does not load browser UI or revised live code.
const fs = require('fs');
const vm = require('vm');
const crypto = require('crypto');
const sourcePath = process.argv[2];
if (!sourcePath) throw new Error('Pass the exact original calculation export path.');
const bytes = fs.readFileSync(sourcePath);
const hash = crypto.createHash('sha256').update(bytes).digest('hex');
if (hash !== 'c36a0dee8514d9e53a5b8b6531ea2371dca4d2f3e15c2174c5e5cfd113eb3bbe') throw new Error('Unexpected source version');
const prefix = bytes.toString('utf8');
const defs = {};
vm.runInNewContext(prefix, {
  safeCalc: (n, d) => { defs[n] = d; },
  toArr: x => Array.isArray(x) ? x : [],
  d3: {sum: (a, f=x=>x) => a.reduce((s,x)=>s+f(x),0)}
}, {timeout: 1000});
const results = {
  kind:'Synthetic probes of original export; no current-dashboard impact estimate',
  node:process.version, platform:process.platform, architecture:process.arch,
  original_source_sha256:hash,
  captured_definitions:Object.keys(defs).length,
  selection:'four verbatim definitions; complete export contained 25',
  null_months:defs.opp_scored.fn([{rent:5,fit:5,capital:1,months_to_cash:null}]),
  null_months_and_capital:defs.opp_scored.fn([{rent:5,fit:5,capital:null,months_to_cash:null}]),
  null_labour:defs.labour_pct.fn([{period:'SYNTHETIC',date:null,index:null}]),
  null_cash:defs.neocloud_metrics.fn([{ticker:'SYNTHETIC',debt:1,finance_lease:null,operating_lease:null,cash:null,ai_revenue_q:1,interest:1,group_revenue_q:1,ebitda:1}],[]),
  null_household:defs.household_status.fn([{act_by_minutes:null}],[{minutes:16.6}],[])
};
if (results.null_months[0].speed !== 5 || results.null_months_and_capital[0].score !== 103 || results.null_labour[0].share !== 0 || results.null_cash[0].cash !== 0 || results.null_household[0].status !== 'Later') throw new Error('Original findings did not reproduce');
console.log(JSON.stringify(results,null,2));
