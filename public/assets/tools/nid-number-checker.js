PO.tool("nid-number-checker",r=>{
r.innerHTML=`<div class="fld" style="max-width:380px"><label for="n">NID number</label><input id="n" inputmode="numeric" placeholder="10, 13 or 17 digits" autocomplete="off"></div><div id="o" aria-live="polite"></div><p class="note">This checks format only. It does not verify identity and nothing leaves your browser.</p>`;
const q=s=>r.querySelector(s);
q("#n").addEventListener("input",()=>{const s=PO.enDigits(q("#n").value).replace(/[\s\-]/g,"");if(!s){q("#o").innerHTML="";return}
 if(!/^\d+$/.test(s)){q("#o").innerHTML='<div class="result bad">Use digits only.</div>';return}
 const L=s.length,yr=new Date().getFullYear();let m;
 if(L===10)m=["Smart NID card (10 digits)","Valid length for a smart card number."];
 else if(L===13)m=["Old NID (13 digits)","Valid length for a 13-digit number."];
 else if(L===17){const by=+s.slice(0,4),ok=by>=1900&&by<=yr;m=ok?["Old NID (17 digits)",`Valid length. The first four digits suggest birth year ${by}.`]:["17 digits, but the year part looks wrong","The first four digits should be a birth year."]}
 else{q("#o").innerHTML=`<div class="result bad">${L} digits entered. Valid lengths are 10, 13 or 17.</div>`;return}
 q("#o").innerHTML=`<div class="result"><div class="big" style="font-size:24px">${m[0]}</div><p>${m[1]}</p></div>`});
});
