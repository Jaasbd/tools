PO.tool("bangla-stylish-text",r=>{
const map=(base,upper,lower,digit)=>s=>[...s].map(c=>{const n=c.charCodeAt(0);
 if(n>=65&&n<=90)return upper?String.fromCodePoint(upper+n-65):c;if(n>=97&&n<=122)return lower?String.fromCodePoint(lower+n-97):c;if(digit&&n>=48&&n<=57)return String.fromCodePoint(digit+n-48);return c}).join("");
const bold=map(0,0x1D400,0x1D41A,0x1D7CE),ital=map(0,0x1D434,0x1D44E),script=map(0,0x1D4D0,0x1D4EA),fraktur=map(0,0x1D56C,0x1D586),dbl=map(0,0x1D538,0x1D552,0x1D7D8),mono=map(0,0x1D670,0x1D68A,0x1D7F6),circ=map(0,0x24B6,0x24D0,0),sans=map(0,0x1D5D4,0x1D5EE,0x1D7EC);
const comb=m=>s=>[...s].map(c=>/\s/.test(c)?c:c+m).join("");
const S=[["Hearts",s=>"♥ ‿ "+s+" ‿ ♥"],["Royal frame",s=>"꧁༺ "+s+" ༻꧂"],["Flowers",s=>"✿ "+s+" ✿"],["Brackets",s=>"【 "+s+" 】"],["Corner marks",s=>"『 "+s+" 』"],["Stars",s=>"★彡 "+s+" 彡★"],["Sparkle",s=>"✧･ﾟ: *✧･ﾟ:* "+s+" *:･ﾟ✧*:･ﾟ✧"],["Crown",s=>"♛ "+s+" ♛"],["Lines",s=>"┈┈ "+s+" ┈┈"],["Arrows",s=>"»»──── "+s+" ────««"],
 ["Underline",comb("\u0332")],["Strikethrough",comb("\u0336")],["Bold (English)",bold],["Italic (English)",ital],["Script (English)",script],["Gothic (English)",fraktur],["Double (English)",dbl],["Monospace (English)",mono],["Circled (English)",circ],["Sans bold (English)",sans]];
r.innerHTML=`<div class="fld"><label for="t">Your text</label><input id="t" value="আমার নাম" autocomplete="off"></div><div id="o"></div>`;
const t=r.querySelector("#t"),o=r.querySelector("#o");
function go(){const v=t.value||"";o.innerHTML=S.map(([n,f],i)=>`<div class="result" style="margin-top:10px;display:flex;gap:12px;align-items:center;justify-content:space-between"><div><div class="lbl">${n}</div><div class="words" style="word-break:break-word">${PO.esc(f(v))}</div></div><button class="btn alt" data-i="${i}">Copy</button></div>`).join("")}
o.addEventListener("click",e=>{const b=e.target.closest("[data-i]");if(b)PO.copy(S[+b.dataset.i][1](t.value||""),b)});
t.addEventListener("input",go);go();
});
