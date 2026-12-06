PO.tool("phonetic-bangla-typing",r=>{
r.innerHTML=`<div class="fld"><label for="t">Type here (English letters)</label><textarea id="t" style="min-height:140px" placeholder="ami bangla bolte pari" autocomplete="off" autocapitalize="off" spellcheck="false"></textarea></div>
<div class="fld" style="margin-top:14px"><label for="o">Bangla text</label><textarea id="o" readonly style="min-height:140px;font-size:20px"></textarea></div>
<div class="acts"><button class="btn" id="c">Copy Bangla</button><button class="btn alt" id="k">Clear</button></div>
<details><summary>Avro typing cheat sheet</summary><div class="scroll"><table class="t"><tr><th>Type</th><th>Get</th><th>Type</th><th>Get</th></tr>
<tr><td>k kh g gh</td><td>ক খ গ ঘ</td><td>a i I u U e</td><td>া ি ী ু ূ ে (আ ই ঈ উ ঊ এ at the start of a word)</td></tr>
<tr><td>Ng ng NG</td><td>ঙ ং ঞ</td><td>O OI OU</td><td>ো ৈ ৌ (ও ঐ ঔ at the start)</td></tr>
<tr><td>c ch j jh</td><td>চ ছ জ ঝ</td><td>o</td><td>silent after a letter, অ at the start</td></tr>
<tr><td>T Th D Dh N</td><td>ট ঠ ড ঢ ণ</td><td>rri</td><td>ঋ or ৃ</td></tr>
<tr><td>t th d dh n</td><td>ত থ দ ধ ন</td><td>rr</td><td>র্ (reph), for example korrmo gives কর্ম</td></tr>
<tr><td>p ph f b bh v m</td><td>প ফ ফ ব ভ ভ ম</td><td>Z y</td><td>্য (ya-fola), য় after a vowel</td></tr>
<tr><td>z r l R Rh</td><td>য র ল ড় ঢ়</td><td>t&#96;&#96;</td><td>ৎ</td></tr>
<tr><td>s sh Sh S h</td><td>স শ ষ শ হ</td><td>^ : $</td><td>ঁ ঃ ৳</td></tr>
<tr><td>kkh gg</td><td>ক্ষ জ্ঞ</td><td>. ,, &#96;</td><td>। , hasanta, break (nothing)</td></tr></table></div>
<p class="note">Capital letters matter, as in Avro: T is ট but t is ত. The letter o is silent after a consonant, so bolte gives বলতে. Type O to get ো, for example tOmar gives তোমার. A backtick ( &#96; ) after a letter forces a vowel sign, for example a&#96; gives া.</p></details>`;
const t=r.querySelector("#t"),o=r.querySelector("#o");
t.addEventListener("input",()=>{o.value=PO.toBangla(t.value)});
r.querySelector("#c").onclick=e=>PO.copy(o.value,e.target);r.querySelector("#k").onclick=()=>{t.value=o.value="";t.focus()};
});
