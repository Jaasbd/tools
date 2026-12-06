PO.tool("emi-calculator",r=>{
r.innerHTML=`<div class="f"><div class="fld"><label for="p">Loan amount (৳)</label><input id="p" inputmode="decimal" value="1000000"></div>
<div class="fld"><label for="i">Yearly interest rate (%)</label><input id="i" inputmode="decimal" value="12"></div>
<div class="fld"><label for="n">Period</label><div style="display:flex;gap:8px"><input id="n" inputmode="numeric" value="5"><select id="u" style="max-width:110px"><option value="y">years</option><option value="m">months</option></select></div></div></div><div id="o"></div>`;
const q=s=>r.querySelector(s);
function go(){const P=PO.val(q("#p")),R=PO.val(q("#i")),N0=PO.val(q("#n")),N=Math.round(q("#u").value==="y"?N0*12:N0);
 if(!(P>0)||!(R>=0)||!(N>0)){q("#o").innerHTML="";return}
 const m=R/1200,emi=m?P*m*Math.pow(1+m,N)/(Math.pow(1+m,N)-1):P/N,tot=emi*N;
 let bal=P,rows="";for(let k=1;k<=N;k++){const it=bal*m,pr=emi-it;bal=Math.max(0,bal-pr);rows+=`<tr><td>${k}</td><td>${PO.fmt(emi,0)}</td><td>${PO.fmt(pr,0)}</td><td>${PO.fmt(it,0)}</td><td>${PO.fmt(bal,0)}</td></tr>`}
 q("#o").innerHTML=`<div class="result"><div class="lbl">Monthly EMI</div><div class="big">৳ ${PO.fmt(emi)}</div><div class="kv"><div><b>৳ ${PO.fmt(tot-P,0)}</b><span>Total interest</span></div><div><b>৳ ${PO.fmt(tot,0)}</b><span>Total payment</span></div><div><b>${N}</b><span>Instalments</span></div></div></div>
 <details><summary>Repayment schedule</summary><div class="scroll"><table class="t"><tr><th>Month</th><th>EMI</th><th>Principal</th><th>Interest</th><th>Balance</th></tr>${rows}</table></div></details>`}
PO.live(r,go);
});
