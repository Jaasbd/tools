PO.tool("admission-marks-calculator",r=>{
const D=[["SSC GPA",5,15],["HSC GPA",5,25],["Admission test marks",100,60]];
r.innerHTML=`<h2 style="font:700 18px var(--hf);margin:0 0 6px">Weighted admission score</h2><p class="lbl" style="margin:0 0 10px">Edit names, totals and weights to match your university's circular.</p>
<div id="rows">${D.map((d,i)=>`<div class="f" style="grid-template-columns:2fr 1fr 1fr 1fr;margin-bottom:8px"><div class="fld"><label for="a${i}">Part</label><input id="a${i}" class="nm" value="${d[0]}"></div><div class="fld"><label for="b${i}">You got</label><input id="b${i}" class="ob" inputmode="decimal"></div><div class="fld"><label for="c${i}">Out of</label><input id="c${i}" class="tt" inputmode="decimal" value="${d[1]}"></div><div class="fld"><label for="d${i}">Weight</label><input id="d${i}" class="wg" inputmode="decimal" value="${d[2]}"></div></div>`).join("")}</div><div id="o"></div>
<h2 style="font:700 18px var(--hf);margin:24px 0 8px">MCQ marks with negative marking</h2>
<div class="f"><div class="fld"><label for="co">Correct answers</label><input id="co" inputmode="numeric"></div><div class="fld"><label for="wr">Wrong answers</label><input id="wr" inputmode="numeric"></div><div class="fld"><label for="pc">Mark per correct</label><input id="pc" inputmode="decimal" value="1"></div><div class="fld"><label for="pw">Penalty per wrong</label><input id="pw" inputmode="decimal" value="0.25"></div></div><div id="o2"></div>`;
const q=s=>r.querySelector(s);
function go(){const O=[...r.querySelectorAll(".ob")],T=[...r.querySelectorAll(".tt")],W=[...r.querySelectorAll(".wg")],N=[...r.querySelectorAll(".nm")];let sc=0,wt=0,rows="",any=false;
 O.forEach((o,i)=>{const a=PO.val(o),t=PO.val(T[i]),w=PO.val(W[i]);if(a>=0&&t>0&&w>=0){any=true;const p=Math.min(a,t)/t*w;sc+=p;wt+=w;rows+=`<tr><td>${PO.esc(N[i].value)}</td><td>${PO.fmt(a,2)} / ${PO.fmt(t,2)}</td><td>${w}</td><td>${PO.fmt(p,2)}</td></tr>`}});
 q("#o").innerHTML=any?`<div class="result"><div class="lbl">Total score out of ${PO.fmt(wt,0)}</div><div class="big">${PO.fmt(sc,2)}</div><div class="scroll"><table class="t"><tr><th>Part</th><th>Marks</th><th>Weight</th><th>Score</th></tr>${rows}</table></div></div>`:"";
 const c=PO.val(q("#co"))||0,w=PO.val(q("#wr"))||0,pc=PO.val(q("#pc"))||0,pw=PO.val(q("#pw"))||0;
 q("#o2").innerHTML=(c||w)?`<div class="result"><div class="lbl">MCQ marks</div><div class="big">${PO.fmt(c*pc-w*pw,2)}</div><div class="kv"><div><b>${PO.fmt(c*pc,2)}</b><span>From correct</span></div><div><b>−${PO.fmt(w*pw,2)}</b><span>Penalty</span></div></div></div>`:""}
PO.live(r,go);
});
