PO.tool("*",async(r,cfg,c)=>{
const slug=r.dataset.slug;let defs={};
try{defs=await (await fetch("/assets/results.json")).json()}catch(e){}
const d=defs[slug];if(!d){r.textContent="This result page is not available right now.";return}
const ov=((c&&c.results)||{})[slug]||{},url=ov.url||d.url,fetchOn=!!ov.fetch,host=(()=>{try{return new URL(url).hostname}catch(e){return ""}})();
const fields=fetchOn?d.fields:d.fields.filter(f=>d.rf.includes(f.id));
if(ov.enabled===false){r.innerHTML='<div class="result">This result page is switched off for now. Please check back later.</div>';return}
const yr=new Date().getFullYear(),years=Array.from({length:8},(_,i)=>yr-i);
r.innerHTML=`<form id="f" novalidate><div class="f">${fields.map(f=>`<div class="fld"><label for="rf_${f.id}">${PO.esc(f.label)}</label>${f.type==="year"?`<select id="rf_${f.id}">${years.map(y=>`<option>${y}</option>`).join("")}</select>`:`<input id="rf_${f.id}" inputmode="text" autocomplete="off" placeholder="${PO.esc(f.ph||"")}" maxlength="30">`}</div>`).join("")}</div>
<div class="acts"><button class="btn" type="submit" id="go">View result</button></div><div id="msg" aria-live="polite"></div></form><div id="out"></div>
<p class="note">Official result site: <b>${PO.esc(host)}</b>. ${PO.esc(d.note||"")} We do not store your roll number. This page is a quick link and is not the official site.${d.verify?" The official address may change each year, so check the circular.":""}</p>`;
const q=s=>r.querySelector(s);
function vals(){const v={},bad=[];fields.forEach(f=>{const x=q("#rf_"+f.id),val=PO.enDigits((x.value||"").trim());v[f.id]=val;
 if(f.req&&!/^[A-Za-z0-9][A-Za-z0-9\-\/ ]{1,29}$/.test(val))bad.push(f.label)});return{v,bad}}
function popup(v){
 const ov=document.createElement("div");ov.className="rh-ov";ov.setAttribute("role","dialog");ov.setAttribute("aria-modal","true");ov.setAttribute("aria-label","Opening official site");
 const rows=fields.map(f=>`<div><span>${PO.esc(f.label)}: <b>${PO.esc(v[f.id])}</b></span><button type="button" data-v="${PO.esc(v[f.id])}">Copy</button></div>`).join("");
 ov.innerHTML=`<div class="rh-box"><h2>Opening the official site</h2><p>You will be taken to <b>${PO.esc(host)}</b> in a moment. Enter your details there to see your result.</p><div class="rh-ring" id="ring"><span id="cd">10</span></div><div class="rh-vals">${rows}</div><div class="acts"><button class="btn" id="now" type="button">Open now</button><button class="btn alt" id="cx" type="button">Cancel</button></div></div>`;
 document.body.append(ov);let n=10,t=setInterval(()=>{n--;ov.querySelector("#cd").textContent=n;ov.querySelector("#ring").style.setProperty("--p",(10-n)*10+"%");if(n<=0){clearInterval(t);location.href=url}},1000);
 const close=()=>{clearInterval(t);ov.remove();document.removeEventListener("keydown",esc)},esc=e=>{if(e.key==="Escape")close()};
 document.addEventListener("keydown",esc);ov.querySelector("#cx").onclick=close;ov.querySelector("#now").onclick=()=>{clearInterval(t);location.href=url};
 ov.addEventListener("click",e=>{const b=e.target.closest("[data-v]");if(b)PO.copy(b.dataset.v,b)});ov.querySelector("#now").focus()}
function show(j){
 const rows=(j.rows||[]).map(x=>`<div><b>${PO.esc(x[1])}</b><span>${PO.esc(x[0])}</span></div>`).join("");
 const tb=j.table&&j.table.rows&&j.table.rows.length?`<div class="scroll"><table class="t"><tr>${(j.table.head||[]).map(h=>`<th>${PO.esc(h)}</th>`).join("")}</tr>${j.table.rows.map(rw=>`<tr>${rw.map(x=>`<td>${PO.esc(x)}</td>`).join("")}</tr>`).join("")}</table></div>`:"";
 q("#out").innerHTML=`<div class="result"><div class="lbl">Result found</div>${j.title?`<div class="big" style="font-size:24px">${PO.esc(j.title)}</div>`:""}<div class="kv">${rows}</div>${tb}${j.note?`<p class="lbl">${PO.esc(j.note)}</p>`:""}<div class="acts"><button class="btn alt" id="ver" type="button">Check on the official site</button></div></div>`;
 q("#ver").onclick=()=>popup(vals().v)}
q("#f").addEventListener("submit",async e=>{e.preventDefault();q("#out").innerHTML="";
 const {v,bad}=vals();if(bad.length){q("#msg").innerHTML=`<div class="msg bad" style="margin-top:10px">Please check: ${PO.esc(bad.join(", "))}.</div>`;return}
 q("#msg").innerHTML="";
 if(!fetchOn){popup(v);return}
 const b=q("#go");b.disabled=true;b.textContent="Looking up…";
 try{const res=await fetch("/api/result/"+slug,{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({fields:v})});const j=await res.json();
  if(j.ok)show(j);else{q("#out").innerHTML=`<div class="result"><p class="bad">${PO.esc(j.error||"The result could not be fetched right now.")}</p><div class="acts"><button class="btn" id="ver" type="button">Open the official site</button></div></div>`;q("#ver").onclick=()=>popup(v)}}
 catch(err){q("#out").innerHTML=`<div class="result"><p class="bad">Could not reach the result service.</p><div class="acts"><button class="btn" id="ver" type="button">Open the official site</button></div></div>`;q("#ver").onclick=()=>popup(v)}
 b.disabled=false;b.textContent="View result"});
});
