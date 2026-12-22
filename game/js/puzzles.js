// The Clockmaker's Vault — the three locks: keypad safe, dial cabinet, chained door; room actions; win.
"use strict";
// books
(()=>{const cols=["#7a3b2e","#2e5a6e","#6e5a2e","#3f6e3a","#5a2e6e","#8a6d2f","#74452a"];let h="";
 for(let r=0;r<3;r++)for(let i=0;i<7;i++){const x=342+i*22,y=140+r*110,w=16+((i*7+r*3)%5);h+=`<rect x="${x}" y="${y}" width="${w}" height="86" fill="${cols[(i+r*2)%7]}" stroke="#1c1206"/>`;}
 $("books").innerHTML=h;
 $("cabDials").innerHTML=[0,1,2].map(i=>`<circle cx="${985+i*70}" cy="470" r="27" fill="#e6c87a" stroke="#5c4718" stroke-width="5"/><text x="${985+i*70}" y="479" text-anchor="middle" font-family="monospace" font-size="24" fill="#402d08" id="cabNum${i}">0</text>`).join("");
})();
// keypad
(()=>{const k=$("keys");["1","2","3","4","5","6","7","8","9","C","0","↵"].forEach(c=>{const b=document.createElement("button");b.textContent=c;b.onclick=()=>padKey(c);k.appendChild(b);});})();
function padDisp(){$("padDisp").textContent=(S.pad+"····").slice(0,4)}
function padKey(c){sfx.key();if(c==="C")S.pad="";else if(c==="↵")return trySafe();
 else if(S.pad.length<4)S.pad+=c; padDisp(); if(S.pad.length===4)setTimeout(trySafe,250);}
function trySafe(){if(S.safe)return;
 if(S.pad===CODE){S.safe=true;unlock(1);sfx.clunk();setTimeout(()=>sfx.good(),200);openPanel(null);
  addItem("🗝","Small key","A small brass key. Fits a drawer, maybe.");
  msg("🔓 <b>Safe open!</b> Inside: a <b>small brass key</b> — added to your inventory. The desk drawer has a matching keyhole.");}
 else{sfx.bad();msg("❌ The keypad buzzes red. Wrong code. <i>What hour did he vanish?</i>");S.pad="";padDisp();}}
// dials
function renderDials(){$("dials").innerHTML=S.dials.map((v,i)=>`<div class="dial"><div class="face" data-d="${i}"><div class="hand" style="transform:translateX(-50%) rotate(${v*36}deg)"></div></div><div class="num">${v}</div></div>`).join("");
 document.querySelectorAll("[data-d]").forEach(el=>el.onclick=()=>{const i=+el.dataset.d;S.dials[i]=(S.dials[i]+1)%10;sfx.dial();renderDials();$("cabNum"+i).textContent=S.dials[i];});}
$("dialTry").onclick=()=>{if(S.cabinet)return;
 if(S.dials.join("")===DIAL_CODE.join("")){S.cabinet=true;unlock(2);sfx.clunk();setTimeout(()=>sfx.good(),200);openPanel(null);
  addItem("✂","Bolt cutters","Heavy cutters. Chains fear them.");
  msg("🔓 <b>Cabinet open!</b> Inside: <b>bolt cutters</b>. The chained door just got nervous.");}
 else{sfx.bad();msg("❌ The dials grind and reset. <i>Peaks, moon, and the hour the bells forgive…</i>");}};
const ACT={
 clock:()=>msg("🕰 The great clock stopped at <b>10:08</b> — hands frozen mid-tick. Every clock in the room agrees. <i>Four digits, hidden in plain sight.</i>"),
 window:()=>msg("🌙 Moon over rooftops. The latch is painted shut — the door is the only way out."),
 painting:()=>msg("🖼 “<b>Seven peaks, one moon.</b>” Count the ridges: seven. One pale moon. The painter signed it <i>E. Vane</i>."),
 shelf:()=>{S.shelf++;if(S.shelf===3&&!S.inv.some(x=>x.name==="Matchbox")){addItem("🔥","Matchbox","Three matches left.");msg("📚 Behind <i>Horology Vol. VII</i> — a <b>matchbox</b>! Added to inventory.");}
  else msg("📚 Horology, astronomy, lock-smithing… one spine sticks out: <i>Vol. VII</i>. Click again to look closer.");},
 lamp:()=>{if(S.sel!==null&&S.inv[S.sel]&&S.inv[S.sel].name==="Matchbox"){msg("🔥 The lamp flares — in its glow, scratch marks on the desk spell: <i>“bells forgive at eight.”</i>");sfx.good();}
  else msg("🪔 A green banker's lamp, cold. It needs a flame.");},
 note:()=>openPanel("notePanel"),
 drawer:()=>{if(S.drawer){msg("🗄 Empty but for pencil shavings and a smell of cedar.");return;}
  if(S.sel!==null&&S.inv[S.sel]&&S.inv[S.sel].name==="Small key"){S.drawer=true;sfx.clunk();S.inv.splice(S.sel,1);S.sel=null;renderInv();
   addItem("📜","Torn page","“…the cabinet keeps what cuts chains.”");
   msg("🔓 Drawer unlocked with the small key! Inside, a <b>torn page</b>: <i>“…the cabinet keeps what cuts chains.”</i>");}
  else{sfx.bad();msg("🔒 Desk drawer — locked. A small brass keyhole. <i>Where would a clockmaker keep a small key?</i>");}},
 safe:()=>{if(S.safe){msg("🔓 The safe stands open and empty. 10:08 — of course.");return;}S.pad="";padDisp();openPanel("padPanel");},
 cabinet:()=>{if(S.cabinet){msg("🔓 Cabinet open. The cutters were the prize.");return;}renderDials();openPanel("dialPanel");},
 door:()=>{if(S.door)return;
  if(S.sel!==null&&S.inv[S.sel]&&S.inv[S.sel].name==="Bolt cutters"){S.door=true;unlock(3);sfx.clunk();
   $("chains").style.display="none";$("padlock").style.display="none";win();}
  else{sfx.bad();msg("⛓ A steel door, chained and padlocked. Bare hands won't do it — you need something that <b>cuts chains</b>.");}},
 rug:()=>msg("🧶 Under the rug: dust, a lost gear, and your own footprints. Nothing else."),
 plant:()=>msg("🌿 A very patient fern. It has seen things. It says nothing."),
};
function win(){clearInterval(S.timer);const t=Math.floor((Date.now()-S.t0)/1000);
 const stars=S.hints===0&&t<300?3:(S.hints<=2?2:1);
 $("stars").textContent="★★★".slice(0,stars)+"☆☆☆".slice(0,3-stars);
 $("winText").innerHTML=`Chains cut, dawn breaking over the rooftops. You escaped the Clockmaker's Vault in <b>${fmt(t)}</b> with <b>${S.hints}</b> hint${S.hints===1?"":"s"}.<br><i>Elias Vane would approve of the timing.</i>`;
 setTimeout(()=>{openPanel("winPanel");sfx.good();},450);
 msg("🌅 <b>The door swings open.</b> Fresh air, birdsong, freedom.");}
