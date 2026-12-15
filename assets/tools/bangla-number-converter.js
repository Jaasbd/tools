PO.tool("bangla-number-converter",r=>{
r.innerHTML=`<div class="fld"><label for="i">Paste your text</label><textarea id="i" placeholder="Example: ১২৩ টাকা or 456 taka"></textarea></div>
<div class="f" style="margin-top:14px"><div class="fld"><label for="b">Bangla digits (০১২৩)</label><textarea id="b" readonly></textarea><div class="acts"><button class="btn alt" id="cb">Copy</button></div></div>
<div class="fld"><label for="e">English digits (0123)</label><textarea id="e" readonly></textarea><div class="acts"><button class="btn alt" id="ce">Copy</button></div></div></div>`;
const i=r.querySelector("#i"),b=r.querySelector("#b"),e=r.querySelector("#e");
i.addEventListener("input",()=>{b.value=PO.bnDigits(PO.enDigits(i.value));e.value=PO.enDigits(i.value)});
r.querySelector("#cb").onclick=x=>PO.copy(b.value,x.target);r.querySelector("#ce").onclick=x=>PO.copy(e.value,x.target);
});
