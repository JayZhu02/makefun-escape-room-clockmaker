// The Clockmaker's Vault — progressive hints and the sound toggle.
"use strict";
const HINTS=["The stopped clock shows a time. Four digits…","Safe code = the hour he vanished: 10:08.","The small key opens the desk drawer — select it in your inventory first.",
"Painting: seven peaks, one moon. Note: bells forgive at eight. Dials = 7 · 1 · 8.","Select the bolt cutters, then click the chained door."];
$("hintBtn").onclick=()=>{const i=Math.min(S.hints,HINTS.length-1);S.hints++;$("hints").textContent=S.hints;msg("💡 <b>Hint:</b> "+HINTS[i]);sfx.click();};
$("soundBtn").onclick=e=>{S.sound=!S.sound;e.target.textContent=S.sound?"🔊 Sound":"🔇 Muted";};
