PO.tool("class-routine-maker",r=>{
const ALL=["Saturday","Sunday","Monday","Tuesday","Wednesday","Thursday","Friday"];
let st={title:"Weekly Class Routine",days:[0,1,2,3,4],periods:6,times:[],cells:{}};
try{const s=JSON.parse(localStorage.getItem("po-routine")||"null");if(s&&s.days)st=Object.assign(st,s)}catch(e){}
r.innerHTML=`<div class="noprint"><div class="f"><div class="fld"><label for="ti">Title</label><input id="ti"></div><div class="fld"><label for="np">Periods per day</label><select id="np">${[3,4,5,6,7,8,9,10].map(x=>`<option>${x}</option>`).join("")}</select></div></div>
<div class="fld" style="margin-top:10px"><label>Days</label><div class="chips">${ALL.map((d,i)=>`<label style="display:flex;gap:6px;align-items:center;border:1px solid var(--line);border-radius:999px;padding:5px 12px;background:var(--bg)"><input type="checkbox" class="dy" value="${i}"> ${d}</label>`).join("")}</div></div></div>
<h2 id="pt" style="font:700 22px var(--hf);margin:18px 0 8px;display:none"></h2><div class="scroll" id="g"></div>
<div class="acts noprint"><button class="btn" id="pr">Print or save PDF</button><button class="btn alt" id="cl">Clear all</button></div><p class="note noprint">Saved in this browser only. Use Print and choose Save as PDF to keep a copy.</p>`;
const q=s=>r.querySelector(s);
const save=()=>{try{localStorage.setItem("po-routine",JSON.stringify(st))}catch(e){}};
function draw(){const D=st.days.slice().sort((a,b)=>a-b);let h=`<table class="t" style="min-width:560px"><tr><th>Day</th>${Array.from({length:st.periods},(_,p)=>`<th style="text-align:center"><input class="tm" data-p="${p}" value="${PO.esc(st.times[p]||"")}" placeholder="Period ${p+1} time" aria-label="Time for period ${p+1}" style="width:100%;min-width:88px;text-align:center;border:1px dashed var(--line);border-radius:6px;background:transparent;color:var(--ink);padding:5px;font:inherit"></th>`).join("")}</tr>`;
 D.forEach(d=>{h+=`<tr><td><b>${ALL[d]}</b></td>${Array.from({length:st.periods},(_,p)=>`<td><input class="ce" data-k="${d}-${p}" value="${PO.esc(st.cells[d+"-"+p]||"")}" aria-label="${ALL[d]} period ${p+1}" style="width:100%;min-width:88px;text-align:center;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink);padding:7px;font:inherit"></td>`).join("")}</tr>`});
 q("#g").innerHTML=h+"</table>";q("#pt").textContent=st.title;q("#pt").style.display=""}
q("#ti").value=st.title;q("#np").value=st.periods;r.querySelectorAll(".dy").forEach(c=>c.checked=st.days.includes(+c.value));
r.addEventListener("input",e=>{const t=e.target;
 if(t.id==="ti"){st.title=t.value;q("#pt").textContent=t.value}
 else if(t.classList.contains("tm"))st.times[+t.dataset.p]=t.value;
 else if(t.classList.contains("ce"))st.cells[t.dataset.k]=t.value;save()});
r.addEventListener("change",e=>{const t=e.target;if(t.id==="np"){st.periods=+t.value;draw();save()}else if(t.classList.contains("dy")){st.days=[...r.querySelectorAll(".dy")].filter(c=>c.checked).map(c=>+c.value);draw();save()}});
q("#pr").onclick=()=>window.print();q("#cl").onclick=()=>{if(confirm("Clear the whole routine?")){st.cells={};st.times=[];save();draw()}};
draw();
});
