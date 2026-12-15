PO.tool("income-tax-calculator",(r,cfg)=>{
const t=cfg.tax;
r.innerHTML=`<div class="f"><div class="fld"><label for="a">Yearly taxable income (৳)</label><input id="a" inputmode="decimal" placeholder="e.g. 900000"><small>Income after exemptions such as the one-third basic exemption.</small></div>
<div class="fld"><label for="w">Taxpayer type</label><select id="w"><option value="general">General (men)</option><option value="female">Woman</option><option value="senior">Age 65 or older</option><option value="disabled">Person with disability</option><option value="freedom_fighter">Gazetted freedom fighter</option></select></div>
<div class="fld"><label for="z">Where you live</label><select id="z"><option value="dhaka_ctg">Dhaka or Chattogram city corporation</option><option value="other_city">Other city corporation</option><option value="other">Elsewhere</option></select></div></div><div id="o"></div>
<p class="note">${PO.esc(t.fy)}. Investment rebate and other credits are not included. Confirm with NBR before you file.</p>`;
const q=s=>r.querySelector(s);
function go(){const inc=PO.val(q("#a"));if(!(inc>=0)){q("#o").innerHTML="";return}
 const free=t.free[q("#w").value];let left=Math.max(0,inc-free),rows="",tax=0,used=free;
 rows+=`<tr><td>Tax-free</td><td>৳ ${PO.fmt(Math.min(inc,free),0)}</td><td>0%</td><td>0</td></tr>`;
 for(const [cap,rate] of t.slabs){if(left<=0)break;const part=cap===null?left:Math.min(left,cap),x=part*rate/100;tax+=x;left-=part;rows+=`<tr><td>${cap===null?"Remaining income":"Next ৳ "+PO.fmt(cap,0)}</td><td>৳ ${PO.fmt(part,0)}</td><td>${rate}%</td><td>${PO.fmt(x,0)}</td></tr>`}
 const min=t.min_tax[q("#z").value],final=inc>free?Math.max(tax,min):0;
 q("#o").innerHTML=`<div class="result"><div class="lbl">Estimated yearly tax</div><div class="big">৳ ${PO.fmt(final,0)}</div>${inc<=free?`<p class="good">Your income is within the tax-free limit of ৳ ${PO.fmt(free,0)}.</p>`:(tax<min?`<p>Slab tax is ৳ ${PO.fmt(tax,0)}, so the minimum tax of ৳ ${PO.fmt(min,0)} applies.</p>`:"")}
 <div class="kv"><div><b>৳ ${PO.fmt(final/12,0)}</b><span>Per month</span></div><div><b>${inc?(final/inc*100).toFixed(1):0}%</b><span>Of your income</span></div></div>
 <div class="scroll"><table class="t"><tr><th>Slab</th><th>Income in slab</th><th>Rate</th><th>Tax (৳)</th></tr>${rows}</table></div></div>`}
PO.live(r,go);
});
