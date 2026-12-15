PO.tool("mobile-banking-cash-out-calculator",(r,cfg)=>{
const P=cfg.mfs||[];
r.innerHTML=`<div class="fld" style="max-width:340px"><label for="a">Cash out amount (৳)</label><input id="a" inputmode="decimal" value="5000"></div>
<div class="scroll"><table class="t" id="t"></table></div>
<p class="note">Rates change and differ by channel (agent, ATM, app). Confirm in your provider's app before you transact.</p>`;
const q=s=>r.querySelector(s);
q("#t").innerHTML=`<tr><th>Provider</th><th>Rate %</th><th>Charge</th><th>Balance needed</th></tr>`+P.map((p,i)=>`<tr><td>${PO.esc(p.name)}</td><td><input class="rt" data-i="${i}" value="${p.pct}" inputmode="decimal" style="width:70px;padding:6px;border:1.5px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink)" aria-label="Rate for ${PO.esc(p.name)}"></td><td class="c"></td><td class="n"></td></tr>`).join("");
function go(){const a=PO.val(q("#a"));[...r.querySelectorAll(".rt")].forEach(i=>{const row=i.closest("tr"),pc=PO.val(i);const ch=a>=0&&pc>=0?a*pc/100:NaN;row.querySelector(".c").textContent=isFinite(ch)?"৳ "+PO.fmt(ch):"-";row.querySelector(".n").textContent=isFinite(ch)?"৳ "+PO.fmt(a+ch):"-"})}
PO.live(r,go);
});
