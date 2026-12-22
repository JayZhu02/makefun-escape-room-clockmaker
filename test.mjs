// Local logic test: runs game/index.html script under a minimal DOM stub.
import { readFileSync } from 'node:fs';
const html = readFileSync(new URL('./game/index.html', import.meta.url), 'utf8');
const modules = ['state','audio','inventory','puzzles','hints']
  .map(n => readFileSync(new URL(`./game/js/${n}.js`, import.meta.url), 'utf8')).join('\n');
const script = modules + html.match(/<script>([\s\S]*)<\/script>/)[1];
class El {
  constructor(tag='div'){ this.tagName=tag; this.children=[]; this.style={}; this.dataset={};
    this.classList={ _s:new Set(), add(c){this._s.add(c)}, remove(c){this._s.delete(c)}, contains(c){return this._s.has(c)} };
    this._html=''; this.textContent=''; this.onclick=null; }
  set innerHTML(v){ this._html=v; this.children=[]; }
  get innerHTML(){ return this._html; }
  appendChild(c){ this.children.push(c); return c; }
  addEventListener(){}
  click(){ if(this.onclick) this.onclick(); }
  querySelectorAll(){ return []; }
}
const byId = {};
const panels = ['padPanel','dialPanel','notePanel','winPanel','introPanel'].map(id=>{ const e=new El(); e.id=id; byId[id]=e; return e; });
globalThis.document = {
  title:'', body:new El('body'),
  getElementById:id=> byId[id] ??= new El(),
  createElement:tag=> new El(tag),
  querySelectorAll:sel=> sel==='.panel' ? panels : [],
  addEventListener(){},
};
globalThis.window = globalThis;
globalThis.location = { search:'?autotest=1', reload(){} };
eval(script);
const pre = document.body.children.find(c=>c.id==='autotest');
console.log(pre ? pre.textContent : 'NO AUTOTEST OUTPUT');
console.log('title:', document.title);
if (!pre || !pre.textContent.split('\n').every(l=>l.startsWith('PASS'))) process.exit(1);
