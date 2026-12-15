PO.tool("vat-calculator",(r,cfg)=>{
const rates=cfg.vat_rates||[15,10,7.5,5];let mode="add";
r.innerHTML=`<div class="seg" id="s"><button data-v="add" aria-pressed="true">Add VAT</button><button data-v="inc" aria-pressed="false">VAT is included</button></div>
<div class="f"><div class="fld"><label for="a">Amount (৳)</label><input id="a" inputmode="decimal" placeholder="10000"></div>
<div class="fld"><label for="r">VAT rate</label><select id="r">${rates.map(x=>`<option value="${x}">${x}%</option>`).join("")}<option value="c">Custom</option></select></div>
<div class="fld" id="cw" hidden><label for="c">Custom rate (%)</label><input id="c" inputmode="decimal"></div></div><div id="o"></div>`;
const q=s=>r.querySelector(s);PO.seg(q("#s"),v=>{mode=v;go()});
function go(){const a=PO.val(q("#a")),rs=q("#r").value;q("#cw").hidden=rs!=="c";const p=rs==="c"?PO.val(q("#c")):+rs;
 if(!(a>=0)||!isFinite(p)){q("#o").innerHTML="";return}
 const net=mode==="add"?a:a/(1+p/100),vat=net*p/100,tot=net+vat;
 q("#o").innerHTML=`<div class="result"><div class="lbl">${mode==="add"?"Total with VAT":"Price without VAT"}</div><div class="big">৳ ${PO.fmt(mode==="add"?tot:net)}</div><div class="kv"><div><b>৳ ${PO.fmt(net)}</b><span>Net price</span></div><div><b>৳ ${PO.fmt(vat)}</b><span>VAT at ${p}%</span></div><div><b>৳ ${PO.fmt(tot)}</b><span>Total price</span></div></div></div>`}
PO.live(r,go);
});
