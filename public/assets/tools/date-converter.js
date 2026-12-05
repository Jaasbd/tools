PO.tool("date-converter",r=>{
const M="বৈশাখ,জ্যৈষ্ঠ,আষাঢ়,শ্রাবণ,ভাদ্র,আশ্বিন,কার্তিক,অগ্রহায়ণ,পৌষ,মাঘ,ফাল্গুন,চৈত্র".split(","),ME="Boishakh,Joishtho,Asharh,Srabon,Bhadro,Ashwin,Kartik,Ogrohayon,Poush,Magh,Falgun,Choitro".split(",");
const leap=y=>y%4===0&&(y%100!==0||y%400===0);
const len=(by,m)=>m<5?31:m===10?(leap(by+594)?31:30):30;
const U=(y,m,d)=>Date.UTC(y,m,d),DAY=864e5;
function toBn(dt){let g=dt.getUTCFullYear();if(dt<U(g,3,14))g--;let days=Math.round((dt-U(g,3,14))/DAY),by=g-593,m=0;while(days>=len(by,m)){days-=len(by,m);m++}return{y:by,m,d:days+1}}
function toG(by,m,d){let days=d-1;for(let i=0;i<m;i++)days+=len(by,i);return new Date(U(by+593,3,14)+days*DAY)}
const today=new Date(),iso=today.getFullYear()+"-"+String(today.getMonth()+1).padStart(2,"0")+"-"+String(today.getDate()).padStart(2,"0");
r.innerHTML=`<div class="seg" id="s"><button data-v="g" aria-pressed="true">English to Bangla and Hijri</button><button data-v="b" aria-pressed="false">Bangla to English</button></div>
<div id="g" class="f one" style="max-width:300px"><div class="fld"><label for="gd">English date</label><input id="gd" type="date" value="${iso}"></div></div>
<div id="b" hidden class="f"><div class="fld"><label for="by">Bangla year</label><input id="by" inputmode="numeric" value="${toBn(new Date(U(today.getFullYear(),today.getMonth(),today.getDate()))).y}"></div><div class="fld"><label for="bm">Month</label><select id="bm">${ME.map((n,i)=>`<option value="${i}">${n} (${M[i]})</option>`).join("")}</select></div><div class="fld"><label for="bd">Day</label><input id="bd" inputmode="numeric" value="1"></div></div><div id="o"></div>
<p class="note">Bangla dates use the revised Bangladesh calendar (new year on 14 April). Hijri dates are calculated and may differ by one day from local moon sighting.</p>`;
const q=s=>r.querySelector(s);let mode="g";
PO.seg(q("#s"),v=>{mode=v;q("#g").hidden=v!=="g";q("#b").hidden=v!=="b";go()});
function show(dt){const b=toBn(dt),wd=dt.toLocaleDateString("en-GB",{weekday:"long",timeZone:"UTC"});let h="-",hb="";
 try{h=new Intl.DateTimeFormat("en-GB-u-ca-islamic-umalqura",{day:"numeric",month:"long",year:"numeric",timeZone:"UTC"}).format(dt)}catch(e){}
 const en=dt.toLocaleDateString("en-GB",{day:"numeric",month:"long",year:"numeric",timeZone:"UTC"});
 q("#o").innerHTML=`<div class="result"><div class="lbl">${wd}</div><div class="kv"><div><b>${en}</b><span>English (Gregorian)</span></div><div><b>${PO.bnDigits(b.d)} ${M[b.m]} ${PO.bnDigits(b.y)}</b><span>Bangla: ${b.d} ${ME[b.m]} ${b.y}</span></div><div><b>${h}</b><span>Hijri</span></div></div></div>`}
function go(){if(mode==="g"){const v=q("#gd").value;if(!v){q("#o").innerHTML="";return}const[p,m,d]=v.split("-").map(Number);show(new Date(U(p,m-1,d)))}
 else{const y=PO.val(q("#by")),m=+q("#bm").value,d=PO.val(q("#bd"));if(!(y>0)||!(d>=1)||d>len(y,m)){q("#o").innerHTML=`<div class="result bad">Enter a valid day (1 to ${y>0?len(y,m):31}).</div>`;return}show(toG(y,m,d))}}
PO.live(r,go);
});
