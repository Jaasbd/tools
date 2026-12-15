PO.tool("bangla-word-counter",r=>{
r.innerHTML=`<div class="fld"><label for="t">Type or paste text</label><textarea id="t" style="min-height:220px" placeholder="Bangla or English text"></textarea></div><div class="kv" id="o"></div>
<div class="acts"><button class="btn alt" id="c">Clear</button></div>`;
const t=r.querySelector("#t"),o=r.querySelector("#o");
function go(){const s=t.value,w=(s.trim().match(/\S+/g)||[]).length,ch=[...s].length,ns=[...s.replace(/\s/g,"")].length,bn=(s.match(/[\u0980-\u09FF]/g)||[]).length;
 const se=(s.match(/[^।.!?]+[।.!?]*/g)||[]).filter(x=>x.trim()).length,pa=s.split(/\n\s*\n/).filter(x=>x.trim()).length,mins=w/200;
 const rt=w?(mins<1?"Under 1 min":Math.ceil(mins)+" min"):"0 min";
 o.innerHTML=[["Words",w],["Characters",ch],["No spaces",ns],["Bangla characters",bn],["Sentences",se],["Paragraphs",pa],["Reading time",rt]].map(([k,v])=>`<div><b>${v}</b><span>${k}</span></div>`).join("")}
t.addEventListener("input",go);r.querySelector("#c").onclick=()=>{t.value="";go();t.focus()};go();
});
