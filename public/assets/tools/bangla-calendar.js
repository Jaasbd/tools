PO.tool("bangla-calendar",r=>{
const M="বৈশাখ,জ্যৈষ্ঠ,আষাঢ়,শ্রাবণ,ভাদ্র,আশ্বিন,কার্তিক,অগ্রহায়ণ,পৌষ,মাঘ,ফাল্গুন,চৈত্র".split(","),ME="Boishakh,Joishtho,Asharh,Srabon,Bhadro,Ashwin,Kartik,Ogrohayon,Poush,Magh,Falgun,Choitro".split(",");
const WD=["শনি","রবি","সোম","মঙ্গল","বুধ","বৃহ","শুক্র"],WE=["Sat","Sun","Mon","Tue","Wed","Thu","Fri"];
const leap=y=>y%4===0&&(y%100!==0||y%400===0),len=(by,m)=>m<5?31:m===10?(leap(by+594)?31:30):30,U=(y,m,d)=>Date.UTC(y,m,d),DAY=864e5;
function toBn(dt){let g=dt.getUTCFullYear();if(dt<U(g,3,14))g--;let days=Math.round((dt-U(g,3,14))/DAY),by=g-593,m=0;while(days>=len(by,m)){days-=len(by,m);m++}return{y:by,m,d:days+1}}
const toG=(by,m,d)=>{let n=d-1;for(let i=0;i<m;i++)n+=len(by,i);return new Date(U(by+593,3,14)+n*DAY)};
const now=new Date(),tb=toBn(new Date(U(now.getFullYear(),now.getMonth(),now.getDate())));let y=tb.y,m=tb.m;
r.innerHTML=`<div class="noprint"><div class="f" style="grid-template-columns:auto 1fr 1fr auto;align-items:end"><button class="btn alt" id="pv" aria-label="Previous month">‹</button><div class="fld"><label for="my">Bangla year</label><input id="my" inputmode="numeric"></div><div class="fld"><label for="mm">Month</label><select id="mm">${ME.map((n,i)=>`<option value="${i}">${n} (${M[i]})</option>`).join("")}</select></div><button class="btn alt" id="nx" aria-label="Next month">›</button></div></div><div id="o"></div><div class="acts noprint"><button class="btn alt" id="td">Go to today</button><button class="btn" id="pr">Print</button></div>`;
const q=s=>r.querySelector(s);
function draw(){q("#my").value=y;q("#mm").value=m;const n=len(y,m),g1=toG(y,m,1),gN=toG(y,m,n),off=(g1.getUTCDay()+1)%7;
 const gm=d=>d.toLocaleDateString("en-GB",{month:"short",timeZone:"UTC"}),span=`${g1.getUTCDate()} ${gm(g1)} – ${gN.getUTCDate()} ${gm(gN)} ${gN.getUTCFullYear()}`;
 let cells="";for(let i=0;i<off;i++)cells+="<div></div>";
 for(let d=1;d<=n;d++){const g=toG(y,m,d),isT=y===tb.y&&m===tb.m&&d===tb.d,fri=g.getUTCDay()===5;
  cells+=`<div style="border:1px solid ${isT?"var(--red)":"var(--line)"};background:${isT?"var(--cyan)":"var(--surface)"};${isT?"color:#06121f;":""}border-radius:10px;padding:6px 4px;text-align:center;min-height:62px"><div style="font:700 21px/1.2 var(--bf);${fri&&!isT?"color:var(--red)":""}">${PO.bnDigits(d)}</div><div style="font-size:12px;opacity:.75">${g.getUTCDate()} ${gm(g)}</div></div>`}
 q("#o").innerHTML=`<h2 style="font:700 24px var(--hf);margin:16px 0 2px">${M[m]} ${PO.bnDigits(y)}</h2><p class="lbl" style="margin:0 0 10px">${ME[m]} ${y} · ${span}</p><div style="display:grid;grid-template-columns:repeat(7,1fr);gap:6px;min-width:0">${WD.map((w,i)=>`<div style="text-align:center;font-weight:600;font-size:13px;${i===6?"color:var(--red)":""}">${w}<br><span style="font-weight:400;opacity:.65">${WE[i]}</span></div>`).join("")}${cells}</div>`}
const step=k=>{m+=k;if(m>11){m=0;y++}if(m<0){m=11;y--}draw()};
q("#pv").onclick=()=>step(-1);q("#nx").onclick=()=>step(1);q("#td").onclick=()=>{y=tb.y;m=tb.m;draw()};q("#pr").onclick=()=>window.print();
q("#my").addEventListener("change",()=>{const v=PO.val(q("#my"));if(v>1300&&v<1600){y=v;draw()}});q("#mm").addEventListener("change",()=>{m=+q("#mm").value;draw()});draw();
});
