PO.tool("age-calculator",r=>{
const t=new Date(),iso=t.getFullYear()+"-"+String(t.getMonth()+1).padStart(2,"0")+"-"+String(t.getDate()).padStart(2,"0");
r.innerHTML=`<div class="f"><div class="fld"><label for="d">Date of birth</label><input id="d" type="date" max="${iso}"></div><div class="fld"><label for="a">Age as of</label><input id="a" type="date" value="${iso}"></div><div class="fld"><label for="n">Digits</label><select id="n"><option value="en">English (123)</option><option value="bn">Bangla (১২৩)</option></select></div></div><div id="o"></div>`;
const q=s=>r.querySelector(s);
function go(){const a=q("#d").value,b=q("#a").value;if(!a||!b){q("#o").innerHTML="";return}
 const[y1,m1,d1]=a.split("-").map(Number),[y2,m2,d2]=b.split("-").map(Number);
 if(Date.UTC(y2,m2-1,d2)<Date.UTC(y1,m1-1,d1)){q("#o").innerHTML='<div class="result bad">The as-of date is before the date of birth.</div>';return}
 let y=y2-y1,m=m2-m1,d=d2-d1;if(d<0){m--;d+=new Date(y2,m2-1,0).getDate()}if(m<0){y--;m+=12}
 const days=Math.round((Date.UTC(y2,m2-1,d2)-Date.UTC(y1,m1-1,d1))/864e5);
 let nb=Date.UTC(y2,m1-1,d1);if(nb<Date.UTC(y2,m2-1,d2))nb=Date.UTC(y2+1,m1-1,d1);const nd=Math.round((nb-Date.UTC(y2,m2-1,d2))/864e5);
 const f=x=>q("#n").value==="bn"?PO.bnDigits(x):String(x);
 q("#o").innerHTML=`<div class="result"><div class="lbl">Exact age</div><div class="big">${f(y)} years, ${f(m)} months, ${f(d)} days</div><div class="kv"><div><b>${f(PO.fmt(days,0))}</b><span>Total days</span></div><div><b>${f(Math.floor(days/7))}</b><span>Total weeks</span></div><div><b>${f(nd)}</b><span>Days to next birthday</span></div></div></div>`}
PO.live(r,go);
});
