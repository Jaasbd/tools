(function(){
const H="্";
const L={K:"ক",L:"খ",M:"গ",N:"ঘ",O:"ঙ",P:"চ",Q:"ছ",R:"জ",S:"ঝ",T:"ঞ",U:"ট",V:"ঠ",W:"ড",X:"ঢ",Y:"ণ",Z:"ত",_:"থ","`":"দ",a:"ধ",b:"ন",c:"প",d:"ফ",e:"ব",f:"ভ",g:"ম",h:"য",i:"র",j:"ল",k:"শ",l:"ষ",m:"স",n:"হ",o:"ড়",p:"ঢ়",q:"য়",r:"ৎ","ÿ":"ক্ষ"};
const V={A:"অ",B:"ই",C:"ঈ",D:"উ",E:"ঊ",F:"ঋ",G:"এ",H:"ঐ",I:"ও",J:"ঔ"};
const PRE={w:"ি","†":"ে","‡":"ে","ˆ":"ৈ","‰":"ৈ"};
const POST={v:"া",x:"ী",y:"ু",z:"ূ","~":"ূ","„":"ৃ","Š":"ৗ",s:"ং",t:"ঃ",u:"ঁ"};
const FOLA={"¨":H+"য","ª":H+"র","«":H+"র","¦":H+"ব"};
const D="০১২৩৪৫৬৭৮৯";
function toUni(src){
 src=src.replace(/Av/g,"\u0001");let out="",pre=[],cur=null;
 const flush=()=>{if(!cur)return;let t=(cur.reph?"র"+H:"")+cur.c+pre.join("")+cur.p;pre=[];out+=t;cur=null};
 for(const ch of src){
  if(ch==="\u0001"){flush();out+=pre.join("")+"আ";pre=[];continue}
  if(PRE[ch]){flush();pre.push(PRE[ch]);continue}
  if(L[ch]){flush();cur={c:L[ch],p:"",reph:false};continue}
  if(FOLA[ch]&&cur){cur.c+=FOLA[ch];continue}
  if(ch==="©"&&cur){cur.reph=true;continue}
  if(POST[ch]&&cur){cur.p+=POST[ch];continue}
  flush();
  if(V[ch]){out+=pre.join("")+V[ch];pre=[];continue}
  if(POST[ch]){out+=POST[ch];continue}
  if(ch==="|"){out+="।";continue}
  if(/[0-9]/.test(ch)){out+=D[+ch];continue}
  out+=pre.join("")+ch;pre=[];
 }
 flush();out+=pre.join("");
 return out.replace(/ে(া)/g,"ো").replace(/ে(ৗ)/g,"ৌ")}
const RL=Object.fromEntries(Object.entries(L).map(([k,v])=>[v,k])),RV=Object.fromEntries(Object.entries(V).map(([k,v])=>[v,k]));
const RPOST={"া":"v","ী":"x","ু":"y","ূ":"z","ৃ":"„","ৗ":"Š","ং":"s","ঃ":"t","ঁ":"u"},RFOLA={"য":"¨","র":"ª","ব":"¦"};
const isC=c=>c&&(RL[c]!==undefined&&c!=="ক্ষ");
function toBijoy(src){
 const A=[...src.normalize("NFD").replace(/ক্ষ/g,"\u0002")];let out="",warn=0,i=0;
 const cons=c=>c==="\u0002"||(RL[c]!==undefined);
 while(i<A.length){const c=A[i];
  if(RV[c]!==undefined&&!(c==="অ"&&A[i+1]==="া")){out+=RV[c];i++;continue}
  if(c==="অ"){i++;continue}
  if(c==="আ"){out+="Av";i++;continue}
  if(cons(c)){
   let reph=false,j=i;
   if(c==="র"&&A[j+1]===H&&cons(A[j+2])){reph=true;j+=2}
   let base=A[j]==="\u0002"?"ÿ":(A[j+1]==="়"?(A[j]==="ড"?"o":A[j]==="ঢ"?"p":A[j]==="য"?"q":RL[A[j]]):RL[A[j]]);
   if(A[j+1]==="়")j++;j++;let cl=base;
   while(A[j]===H&&cons(A[j+1])){const n=A[j+1];
    if(n!=="\u0002"&&RFOLA[n]&&A[j+2]!=="়"){cl+=RFOLA[n];j+=2}
    else{warn++;cl+=(n==="\u0002"?"ÿ":RL[n]);j+=2}}
   let pre="",post="";
   while(j<A.length&&(RPOST[A[j]]||"িেৈ".includes(A[j]))){const k=A[j];
    if(k==="ি")pre+="w";else if(k==="ে")pre+="‡";else if(k==="ৈ")pre+="‰";else post+=RPOST[k];j++}
   out+=pre+cl+(reph?"©":"")+post;i=j;continue}
  const d=D.indexOf(c);if(d>=0){out+=d;i++;continue}
  if(c==="।"){out+="|";i++;continue}
  if(c==="়"){i++;continue}
  out+=RPOST[c]||c;i++}
 return{text:out,warn}}
PO.bijoy={toUni,toBijoy};
PO.tool("bijoy-unicode-converter",r=>{
 let mode="u";
 r.innerHTML=`<div class="seg" id="s"><button data-v="u" aria-pressed="true">Bijoy to Unicode</button><button data-v="b" aria-pressed="false">Unicode to Bijoy</button></div>
 <div class="f"><div class="fld"><label for="i" id="il">Paste Bijoy text</label><textarea id="i" placeholder="Example: Avgvi evsjv"></textarea></div><div class="fld"><label for="o" id="ol">Unicode result</label><textarea id="o" readonly></textarea></div></div>
 <div class="acts"><button class="btn" id="c">Copy result</button><button class="btn alt" id="x">Try an example</button><button class="btn alt" id="k">Clear</button></div><div id="w" aria-live="polite"></div>
 <p class="note">English words inside Bijoy text cannot be told apart from Bijoy letters, so convert only the Bangla parts. Some rare conjunct letters may need a manual fix.</p>`;
 const q=s=>r.querySelector(s);
 function go(){const v=q("#i").value;if(mode==="u"){q("#o").value=toUni(v);q("#w").innerHTML=""}else{const x=toBijoy(v);q("#o").value=x.text;q("#w").innerHTML=x.warn?`<div class="result">${x.warn} conjunct letter${x.warn>1?"s":""} could not be converted and show as separate letters. Check them by hand.</div>`:""}}
 PO.seg(q("#s"),v=>{mode=v;q("#il").textContent=v==="u"?"Paste Bijoy text":"Paste Unicode Bangla";q("#ol").textContent=v==="u"?"Unicode result":"Bijoy result";q("#i").placeholder=v==="u"?"Example: Avgvi evsjv":"Example: আমার বাংলা";q("#i").value="";go()});
 q("#i").addEventListener("input",go);q("#c").onclick=e=>PO.copy(q("#o").value,e.target);q("#k").onclick=()=>{q("#i").value="";go()};
 q("#x").onclick=()=>{q("#i").value=mode==="u"?"Avgvi mvbvi evsjv‡`k":"আমার সোনার বাংলাদেশ";go()};
});
})();
