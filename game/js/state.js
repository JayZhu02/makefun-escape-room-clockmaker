// The Clockmaker's Vault — shared state, message line, panels, lock counter.
"use strict";
const $=id=>document.getElementById(id);
const S={started:false,t0:0,timer:null,locks:0,hints:0,inv:[],sel:null,safe:false,cabinet:false,door:false,pad:"",dials:[0,0,0],sound:true,drawer:false,shelf:0};
const CODE="1008", DIAL_CODE=[7,1,8];
function msg(h){$("msg").innerHTML=h}
function fmt(s){return String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0")}
function openPanel(id){document.querySelectorAll(".panel").forEach(p=>p.classList.remove("on"));if(id)$(id).classList.add("on");}
function unlock(n){S.locks=n;$("locks").textContent=n;}
