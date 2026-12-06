PO.tool("fdr-dps-calculator",(r,cfg)=>{
let mode="fdr";const tx=(cfg.fdr&&cfg.fdr.source_tax)||10;
r.innerHTML=`<div class="seg" id="s"><button data-v="fdr" aria-pressed="true">FDR (one deposit)</button><button data-v="dps" aria-pressed="false">DPS (monthly)</button></div>
<div class="f"><div class="fld"><label for="a" id="al">Deposit amount (৳)</label><input id="a" inputmode="decimal" value="500000"></div>
<div class="fld"><label for="r">Yearly interest rate (%)</label><input id="r" inputmode="decimal" value="8"></div>
<div class="fld"><label for="y">Period (years)</label><input id="y" inputmode="decimal" value="3"></div>
<div class="fld"><label for="t">Tax on interest (%)</label><input id="t" inputmode="decimal" value="${tx}"></div></div><div id="o"></div>
<p class="note">FDR compounds quarterly. DPS is approximated with monthly compounding. Banks may differ and may charge excise duty.</p>`;
const q=s=>r.querySelector(s);PO.seg(q("#s"),v=>{mode=v;q("#al").textContent=v==="fdr"?"Deposit amount (৳)":"Monthly deposit (৳)";q("#a").value=v==="fdr"?500000:5000;go()});
function go(){const A=PO.val(q("#a")),R=PO.val(q("#r"))/100,Y=PO.val(q("#y")),T=PO.val(q("#t"))||0;if(!(A>0)||!(R>=0)||!(Y>0)){q("#o").innerHTML="";return}
 let dep,mat;if(mode==="fdr"){dep=A;mat=A*Math.pow(1+R/4,4*Y)}else{const n=Math.round(Y*12),m=R/12;dep=A*n;mat=0;for(let k=1;k<=n;k++)mat+=A*Math.pow(1+m,n-k+1)}
 const gi=mat-dep,tax=gi*T/100,net=gi-tax;
 q("#o").innerHTML=`<div class="result"><div class="lbl">Estimated amount you receive</div><div class="big">৳ ${PO.fmt(dep+net,0)}</div><div class="kv"><div><b>৳ ${PO.fmt(dep,0)}</b><span>Total deposited</span></div><div><b>৳ ${PO.fmt(gi,0)}</b><span>Interest before tax</span></div><div><b>৳ ${PO.fmt(tax,0)}</b><span>Tax deducted</span></div><div><b>৳ ${PO.fmt(net,0)}</b><span>Interest after tax</span></div></div></div>`}
PO.live(r,go);
});
