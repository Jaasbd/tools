PO.tool("rent-share-calculator",r=>{
let n=3;
r.innerHTML=`<div class="f"><div class="fld"><label for="rent">Rent, split by weight (৳)</label><input id="rent" inputmode="decimal" placeholder="e.g. 20000"></div><div class="fld"><label for="bill">Bills, split equally (৳)</label><input id="bill" inputmode="decimal" placeholder="Electricity, gas, internet" value="0"></div></div>
<h2 style="font:700 18px var(--hf);margin:18px 0 8px">People</h2><div id="rows"></div><div class="acts"><button class="btn alt" id="add">Add person</button><button class="btn alt" id="rm">Remove last</button></div><div id="o"></div>`;
const q=s=>r.querySelector(s);
function rows(){const cur=[...r.querySelectorAll(".nm")].map((x,i)=>[x.value,r.querySelectorAll(".wt")[i].value]);
 q("#rows").innerHTML=Array.from({length:n},(_,i)=>`<div class="rowline"><div class="fld"><label for="n${i}">Name</label><input class="nm" id="n${i}" value="Person ${i+1}"></div><div class="fld"><label for="w${i}">Weight</label><input class="wt" id="w${i}" inputmode="decimal" value="1"></div><span></span></div>`).join("");
 cur.forEach((v,i)=>{const a=r.querySelectorAll(".nm")[i],b=r.querySelectorAll(".wt")[i];if(a){a.value=v[0];b.value=v[1]}})}
function go(){const rent=PO.val(q("#rent"))||0,bill=PO.val(q("#bill"))||0,W=[...r.querySelectorAll(".wt")].map(x=>PO.val(x)||0),N=[...r.querySelectorAll(".nm")].map(x=>x.value||"Person"),T=W.reduce((a,b)=>a+b,0);
 if(!(rent>0||bill>0)||!(T>0)){q("#o").innerHTML="";return}
 const rows=W.map((w,i)=>{const a=rent*w/T,b=bill/W.length;return`<tr><td>${PO.esc(N[i])}</td><td>${PO.fmt(a,0)}</td><td>${PO.fmt(b,0)}</td><td><b>${PO.fmt(a+b,0)}</b></td></tr>`}).join("");
 q("#o").innerHTML=`<div class="result"><div class="lbl">Total to collect</div><div class="big">৳ ${PO.fmt(rent+bill,0)}</div><div class="scroll"><table class="t"><tr><th>Person</th><th>Rent</th><th>Bills</th><th>Pays</th></tr>${rows}</table></div></div>`}
rows();q("#add").onclick=()=>{n++;rows();go()};q("#rm").onclick=()=>{if(n>1){n--;rows();go()}};PO.live(r,go);
});
