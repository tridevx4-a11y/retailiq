// Run with Node after python run.py. Only evaluates the local demo script.
const fs = require("node:fs");
const assert = require("node:assert/strict");
const html = fs.readFileSync("build/dashboard.html","utf8");
const script = html.split("<script>")[1].split("</script>")[0];
const fields = {};
global.Option = class {constructor(value){this.value=value}};
global.document = {
  getElementById(id){
    return fields[id] ??= {value:id==="year"?"2025":"", add(o){this.value ||= o.value}};
  },
  querySelectorAll(){return Object.values(fields)}
};
eval(script + `
assert.equal(totals('2025','All','All').reduce((s,r)=>s+r[1],0),11626475);
assert.equal(totals('2024','Lamp','All').reduce((s,r)=>s+r[2],0),1390950);
for(const p of ['All','Mug','Bag','Lamp'])
 for(const r of ['All','South','North','West','East','Unknown'])
  for(const y of [2024,2025]){
    el('year').value=y;
    el('region').value=r;
    el('product').value=p;
    render();
    assert(!/NaN|undefined|Infinity/.test(el('bars').innerHTML+el('cards').innerHTML));
  }
`);
console.log("48 filter combinations passed");
