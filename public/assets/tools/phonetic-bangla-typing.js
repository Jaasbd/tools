PO.tool("phonetic-bangla-typing",r=>{
r.innerHTML=`<div class="fld"><label for="t">Type here (English letters)</label><textarea id="t" style="min-height:140px" placeholder="ami bangla bolte pari" autocomplete="off" autocapitalize="off" spellcheck="false"></textarea></div>
<div class="fld" style="margin-top:14px"><label for="o">Bangla text</label><textarea id="o" readonly style="min-height:140px;font-size:20px"></textarea></div>
<div class="acts"><button class="btn" id="c">Copy Bangla</button><button class="btn alt" id="k">Clear</button></div>
<details><summary>Typing cheat sheet</summary><div class="scroll"><table class="t"><tr><th>Type</th><th>Get</th><th>Type</th><th>Get</th></tr>
<tr><td>k kh g gh Ng</td><td>ক খ গ ঘ ঙ</td><td>a i I u U</td><td>া ি ী ু ূ (আ ই ঈ উ ঊ at start)</td></tr>
<tr><td>c ch j jh</td><td>চ ছ জ ঝ</td><td>e oi O ou</td><td>ে ৈ ো ৌ</td></tr>
<tr><td>T Th D Dh N</td><td>ট ঠ ড ঢ ণ</td><td>rri</td><td>ঋ ৃ</td></tr>
<tr><td>t th d dh n</td><td>ত থ দ ধ ন</td><td>ng  :  ^</td><td>ং ঃ ঁ</td></tr>
<tr><td>p ph b bh m</td><td>প ফ ব ভ ম</td><td>R Rh y</td><td>ড় ঢ় য়</td></tr>
<tr><td>z r l sh Sh s h</td><td>য র ল শ ষ স হ</td><td>kkh nj ngg</td><td>ক্ষ ঞ্জ ঙ্গ</td></tr>
<tr><td>.</td><td>।</td><td>$</td><td>৳</td></tr></table></div>
<p class="note">Letters typed together join into conjuncts: kt gives ক্ত. Type o between letters to stop joining: bolote gives বলতে. Use O for ো: tOmar gives তোমার. Use the backtick key (&#96;) to break a join.</p></details>`;
const t=r.querySelector("#t"),o=r.querySelector("#o");
t.addEventListener("input",()=>{o.value=PO.toBangla(t.value)});
r.querySelector("#c").onclick=e=>PO.copy(o.value,e.target);r.querySelector("#k").onclick=()=>{t.value=o.value="";t.focus()};
});
