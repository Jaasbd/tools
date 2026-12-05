PO.tool("mobile-operator-detector",r=>{
const OP={"013":"Grameenphone","017":"Grameenphone","014":"Banglalink","019":"Banglalink","015":"Teletalk","016":"Robi (former Airtel)","018":"Robi"};
r.innerHTML=`<div class="fld" style="max-width:380px"><label for="n">Mobile number</label><input id="n" inputmode="tel" placeholder="01712345678 or +8801712345678" autocomplete="off"></div><div id="o" aria-live="polite"></div>`;
const q=s=>r.querySelector(s);
q("#n").addEventListener("input",()=>{let s=PO.enDigits(q("#n").value).replace(/[\s\-()]/g,"");if(!s){q("#o").innerHTML="";return}
 s=s.replace(/^\+?880/,"0");
 if(!/^01[3-9]\d{8}$/.test(s)){q("#o").innerHTML=`<div class="result bad">Not a valid Bangladeshi mobile format. It should be 11 digits starting 013 to 019, like 01712345678.</div>`;return}
 q("#o").innerHTML=`<div class="result"><div class="lbl">Operator by prefix ${s.slice(0,3)}</div><div class="big">${OP[s.slice(0,3)]}</div><p class="lbl">International format: +880${s.slice(1)}. If the number was ported, it may now be on another network.</p></div>`});
});
