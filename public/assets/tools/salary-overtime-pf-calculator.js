PO.tool("salary-overtime-pf-calculator",(r,cfg)=>{
const s=cfg.salary||{ot_divisor:208,ot_multiplier:2};
r.innerHTML=`<h2 style="font:700 19px var(--hf);margin:0 0 10px">Overtime</h2><div class="f"><div class="fld"><label for="b">Monthly basic salary (৳)</label><input id="b" inputmode="decimal" placeholder="15000"></div><div class="fld"><label for="h">Overtime hours in the month</label><input id="h" inputmode="decimal" placeholder="40"></div></div><div id="o1"></div>
<h2 style="font:700 19px var(--hf);margin:26px 0 10px">Provident fund</h2><div class="f"><div class="fld"><label for="e">Your contribution (% of basic)</label><input id="e" inputmode="decimal" value="10"></div><div class="fld"><label for="m">Employer contribution (%)</label><input id="m" inputmode="decimal" value="10"></div><div class="fld"><label for="y">Years of service</label><input id="y" inputmode="decimal" value="10"></div><div class="fld"><label for="i">Yearly interest on fund (%)</label><input id="i" inputmode="decimal" value="8"></div></div><div id="o2"></div>`;
const q=x=>r.querySelector(x);
function go(){const b=PO.val(q("#b")),h=PO.val(q("#h"))||0;
 if(b>0){const hr=b/s.ot_divisor*s.ot_multiplier;q("#o1").innerHTML=`<div class="result"><div class="lbl">Overtime pay this month</div><div class="big">৳ ${PO.fmt(hr*h)}</div><div class="kv"><div><b>৳ ${PO.fmt(hr)}</b><span>Overtime rate per hour</span></div><div><b>৳ ${PO.fmt(b/s.ot_divisor)}</b><span>Basic rate per hour</span></div></div></div>`}else q("#o1").innerHTML="";
 const e=PO.val(q("#e"))||0,m=PO.val(q("#m"))||0,y=PO.val(q("#y")),i=(PO.val(q("#i"))||0)/1200;
 if(b>0&&y>0){const n=Math.round(y*12),mo=b*(e+m)/100;let f=0;for(let k=0;k<n;k++)f=(f+mo)*(1+i);
  q("#o2").innerHTML=`<div class="result"><div class="lbl">Estimated fund after ${y} years</div><div class="big">৳ ${PO.fmt(f,0)}</div><div class="kv"><div><b>৳ ${PO.fmt(mo,0)}</b><span>Monthly contribution</span></div><div><b>৳ ${PO.fmt(mo*n,0)}</b><span>Total contributed</span></div><div><b>৳ ${PO.fmt(f-mo*n,0)}</b><span>Interest earned</span></div></div></div>`}else q("#o2").innerHTML=""}
PO.live(r,go);
});
