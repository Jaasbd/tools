PO.tool("ssc-hsc-gpa-calculator",r=>{
const G=[["A+",5],["A",4],["A-",3.5],["B",3],["C",2],["D",1],["F",0]];
const opt=s=>G.map(g=>`<option value="${g[1]}"${g[0]===s?" selected":""}>${g[0]} (${g[1].toFixed(2)})</option>`).join("");
let n=8;
r.innerHTML=`<div id="rows"></div><div class="acts"><button class="btn alt" id="add">Add subject</button><button class="btn alt" id="rm">Remove last</button></div>
<div class="fld" style="margin-top:16px;max-width:340px"><label for="f">4th subject grade (optional)</label><select id="f"><option value="">None</option>${opt("")}</select></div><div id="o"></div>`;
const q=s=>r.querySelector(s);
function rows(){const cur=[...r.querySelectorAll(".sg")].map(s=>s.value);q("#rows").innerHTML=Array.from({length:n},(_,i)=>`<div class="fld"><label for="s${i}">Subject ${i+1}</label><select class="sg" id="s${i}">${opt("A+")}</select></div>`).join("");r.querySelectorAll(".sg").forEach((s,i)=>{if(cur[i]!==undefined)s.value=cur[i]})}
function go(){const p=[...r.querySelectorAll(".sg")].map(s=>+s.value),f=q("#f").value;let fail=p.some(x=>x===0),tot=p.reduce((a,b)=>a+b,0);
 if(f!==""&&+f>2)tot+=+f-2;let gpa=fail?0:Math.min(5,tot/p.length);
 const L=gpa>=5?"A+":gpa>=4?"A":gpa>=3.5?"A-":gpa>=3?"B":gpa>=2?"C":gpa>=1?"D":"F";
 q("#o").innerHTML=`<div class="result"><div class="lbl">Your GPA</div><div class="big">${gpa.toFixed(2)} <span style="font-size:20px">(${fail?"F, failed":L})</span></div>${fail?'<p class="bad">An F in a main subject gives GPA 0.00 under the standard rule.</p>':""}<div class="kv"><div><b>${p.length}</b><span>Main subjects</span></div><div><b>${(+f>2?+f-2:0).toFixed(2)}</b><span>4th subject bonus points</span></div></div></div>`}
rows();q("#add").onclick=()=>{n++;rows();go()};q("#rm").onclick=()=>{if(n>1){n--;rows();go()}};PO.live(r,go);
});
