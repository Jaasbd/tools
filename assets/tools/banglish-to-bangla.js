PO.tool("banglish-to-bangla",r=>{
let mode="b";
r.innerHTML=`<div class="seg" id="s"><button data-v="b" aria-pressed="true">Banglish to Bangla</button><button data-v="e" aria-pressed="false">Bangla to Banglish</button></div>
<div class="f"><div class="fld"><label for="i" id="il">Banglish text</label><textarea id="i" placeholder="ami bhalo achi" autocapitalize="off" spellcheck="false"></textarea></div><div class="fld"><label for="o" id="ol">Bangla result</label><textarea id="o" readonly></textarea></div></div>
<div class="acts"><button class="btn" id="c">Copy result</button><button class="btn alt" id="k">Clear</button></div>
<p class="note">Banglish to Bangla follows Avro Phonetic rules. Capital letters matter: T is ট, t is ত, and O gives ো, for example tOmar gives তোমার. Bangla to Banglish is a best guess because Banglish has no fixed spelling.</p>`;
const q=s=>r.querySelector(s);
const go=()=>{q("#o").value=mode==="b"?PO.toBangla(q("#i").value):PO.toBanglish(q("#i").value)};
PO.seg(q("#s"),v=>{mode=v;q("#il").textContent=v==="b"?"Banglish text":"Bangla text";q("#ol").textContent=v==="b"?"Bangla result":"Banglish result";q("#i").value="";q("#i").placeholder=v==="b"?"ami bhalo achi":"আমি ভালো আছি";go()});
q("#i").addEventListener("input",go);q("#c").onclick=e=>PO.copy(q("#o").value,e.target);q("#k").onclick=()=>{q("#i").value="";go()};
});
