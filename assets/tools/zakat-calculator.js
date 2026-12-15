PO.tool("zakat-calculator",(r,cfg)=>{
const z=cfg.zakat||{silver_nisab_g:612.36,gold_nisab_g:87.48,rate:2.5};
const F=(id,l,v="",h="")=>`<div class="fld"><label for="${id}">${l}</label><input id="${id}" inputmode="decimal" value="${v}">${h?`<small>${h}</small>`:""}</div>`;
r.innerHTML=`<div class="f">${F("sp","Silver price per gram (৳)","","Enter today's market price")}${F("gp","Gold price per gram (৳)","","Enter today's market price")}</div>
<div class="f" style="margin-top:14px">${F("cash","Cash in hand (৳)")}${F("bank","Bank and savings (৳)")}${F("gg","Gold you own (grams)")}${F("sg","Silver you own (grams)")}${F("biz","Business stock and goods (৳)")}${F("rec","Money owed to you, sure to be paid (৳)")}${F("oth","Other savings and investments (৳)")}${F("debt","Debts due now (৳)")}</div><div id="o"></div>
<p class="note">Zakat is due when wealth stays above the nisab for a full lunar year. Ask a trusted scholar about your case.</p>`;
const q=s=>r.querySelector(s),v=id=>PO.val(q("#"+id))||0;
function go(){const sp=v("sp"),gp=v("gp");if(!sp){q("#o").innerHTML='<div class="result">Enter today\'s silver price to calculate the nisab.</div>';return}
 const nis=sp*z.silver_nisab_g,tot=v("cash")+v("bank")+v("gg")*gp+v("sg")*sp+v("biz")+v("rec")+v("oth")-v("debt"),ok=tot>=nis,due=ok?tot*z.rate/100:0;
 q("#o").innerHTML=`<div class="result"><div class="lbl">Zakat due</div><div class="big">৳ ${PO.fmt(due,0)}</div><p class="${ok?"good":"bad"}">${ok?"Your wealth is above the nisab.":"Your wealth is below the nisab, so zakat is not due."}</p><div class="kv"><div><b>৳ ${PO.fmt(tot,0)}</b><span>Net zakatable wealth</span></div><div><b>৳ ${PO.fmt(nis,0)}</b><span>Nisab (${z.silver_nisab_g} g silver)</span></div><div><b>${z.rate}%</b><span>Zakat rate</span></div></div></div>`}
PO.live(r,go);
});
