// The Clockmaker's Vault — inventory slots: select an item, then click where to use it.
"use strict";
function renderInv(){const el=$("slots");el.innerHTML="";
 for(let i=0;i<5;i++){const d=document.createElement("div");d.className="slot"+(S.sel===i?" sel":"");
  if(S.inv[i]){d.innerHTML=`<span class="ic">${S.inv[i].ic}</span>${S.inv[i].name}`;d.title=S.inv[i].desc;d.onclick=()=>{S.sel=S.sel===i?null:i;sfx.click();msg(S.sel===null?"Item put away.":`<b>${S.inv[i].name}</b> selected — ${S.inv[i].desc} Now click where to use it.`);renderInv();};}
  else d.innerHTML='<span class="ic" style="opacity:.25">·</span>empty';
  el.appendChild(d);}}
function addItem(ic,name,desc){if(S.inv.some(x=>x.name===name))return;S.inv.push({ic,name,desc});renderInv();sfx.good();}
