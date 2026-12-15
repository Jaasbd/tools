PO.tool("taka-in-words",r=>{
r.innerHTML=`<div class="fld"><label for="a">Amount in taka</label><input id="a" inputmode="decimal" placeholder="e.g. 125000.50" autocomplete="off"><small>Bangla digits, commas and decimals are fine.</small></div>
<div class="result" aria-live="polite"><div class="lbl">Bangla</div><div class="words" id="bn">-</div><div class="acts"><button class="btn alt" id="cb">Copy Bangla</button></div>
<div class="lbl" style="margin-top:16px">English</div><div class="words" id="en">-</div><div class="acts"><button class="btn alt" id="ce">Copy English</button></div></div>`;
const a=r.querySelector("#a"),bn=r.querySelector("#bn"),en=r.querySelector("#en");
a.addEventListener("input",()=>{const x=PO.taka(a.value);if(!x){bn.textContent=en.textContent="-"}else if(x.err){bn.textContent=en.textContent=x.err}else{bn.textContent=x.bn;en.textContent=x.en}});
r.querySelector("#cb").onclick=e=>PO.copy(bn.textContent,e.target);r.querySelector("#ce").onclick=e=>PO.copy(en.textContent,e.target);
});
