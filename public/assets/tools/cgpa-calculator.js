PO.tool("cgpa-calculator",r=>{
let n=6;
r.innerHTML=`<div id="rows"></div><div class="acts"><button class="btn alt" id="add">Add course</button><button class="btn alt" id="rm">Remove last</button></div><div id="o"></div>`;
const q=s=>r.querySelector(s);
function rows(){const cur=[...r.querySelectorAll(".cr")].map((c,i)=>[c.value,r.querySelectorAll(".gp")[i].value]);
 q("#rows").innerHTML=Array.from({length:n},(_,i)=>`<div class="rowline"><div class="fld"><label for="c${i}">Course ${i+1} credits</label><input class="cr" id="c${i}" inputmode="decimal" value="3"></div><div class="fld"><label for="g${i}">Grade point</label><input class="gp" id="g${i}" inputmode="decimal" placeholder="0 to 4"></div><span></span></div>`).join("");
 cur.forEach((v,i)=>{const c=r.querySelectorAll(".cr")[i],g=r.querySelectorAll(".gp")[i];if(c){c.value=v[0];g.value=v[1]}})}
function go(){const C=[...r.querySelectorAll(".cr")],Gp=[...r.querySelectorAll(".gp")];let cr=0,pt=0,bad=false;
 C.forEach((c,i)=>{const a=PO.val(c),g=PO.val(Gp[i]);if(a>0&&g>=0){if(g>4)bad=true;cr+=a;pt+=a*g}});
 q("#o").innerHTML=bad?'<div class="result bad">Grade points must be between 0 and 4.</div>':cr?`<div class="result"><div class="lbl">Your CGPA</div><div class="big">${(pt/cr).toFixed(2)}</div><div class="kv"><div><b>${PO.fmt(cr,1)}</b><span>Total credits</span></div><div><b>${PO.fmt(pt,2)}</b><span>Total grade points</span></div></div></div>`:""}
rows();q("#add").onclick=()=>{n++;rows();go()};q("#rm").onclick=()=>{if(n>1){n--;rows();go()}};PO.live(r,go);
});
