(function(){
const PO=window.PO=window.PO||{tools:{}};
const H="্";
const CONS={kkh:"ক্ষ",ngg:"ঙ্গ",nj:"ঞ্জ",nc:"ঞ্চ",chh:"ছ",kh:"খ",gh:"ঘ",Ng:"ঙ",ch:"চ",jh:"ঝ",Th:"ঠ",Dh:"ঢ",th:"থ",dh:"ধ",ph:"ফ",bh:"ভ",sh:"শ",Sh:"ষ",Rh:"ঢ়",
 k:"ক",g:"গ",c:"চ",j:"জ",T:"ট",D:"ড",N:"ণ",t:"ত",d:"দ",n:"ন",p:"প",f:"ফ",b:"ব",m:"ম",z:"য",r:"র",l:"ল",s:"স",S:"শ",h:"হ",R:"ড়",y:"য়",v:"ভ",w:"ও",q:"ক",x:"ক্স",Z:"য"};
const VOW={rri:["ঋ","ৃ"],oi:["ঐ","ৈ"],ou:["ঔ","ৌ"],ii:["ঈ","ী"],uu:["ঊ","ূ"],aa:["আ","া"],a:["আ","া"],i:["ই","ি"],I:["ঈ","ী"],u:["উ","ু"],U:["ঊ","ূ"],e:["এ","ে"],O:["ও","ো"],o:["অ",""]};
const SPEC={":":"ঃ","^":"ঁ",".":"।","$":"৳"};
const ck=Object.keys(CONS).sort((a,b)=>b.length-a.length),vk=Object.keys(VOW).sort((a,b)=>b.length-a.length);
const isL=c=>/[A-Za-z]/.test(c||"");
PO.toBangla=function(src){
 let out="",i=0,cons=false,kar=false;
 while(i<src.length){
  const rest=src.slice(i),ch=src[i];
  if(ch==="`"){cons=false;kar=false;i++;continue}
  if(rest.startsWith("ng")&&!/^ngg/.test(rest)){out+="ং";cons=false;kar=false;i+=2;continue}
  let m=ck.find(k=>rest.startsWith(k));
  if(m){let v=CONS[m];if(m==="y"&&cons)v="য";if(cons)out+=H;out+=v;cons=true;kar=false;i+=m.length;continue}
  m=vk.find(k=>rest.startsWith(k));
  if(m){let v=VOW[m];
   if(m==="o"){const next=src[i+1];
    if(cons&&(!isL(next)||kar)){out+="ো"}else if(cons){/* inherent */}else out+=v[0];
   }else out+=cons?v[1]:v[0];
   kar=cons&&m!=="o";cons=false;i+=m.length;continue}
  if(SPEC[ch]){out+=SPEC[ch];cons=false;kar=false;i++;continue}
  if(/[0-9]/.test(ch)){out+="০১২৩৪৫৬৭৮৯"[+ch];cons=false;kar=false;i++;continue}
  out+=ch;cons=false;kar=false;i++;
 }
 return out};
const RC={"ক":"k","খ":"kh","গ":"g","ঘ":"gh","ঙ":"ng","চ":"ch","ছ":"chh","জ":"j","ঝ":"jh","ঞ":"n","ট":"t","ঠ":"th","ড":"d","ঢ":"dh","ণ":"n","ত":"t","থ":"th","দ":"d","ধ":"dh","ন":"n","প":"p","ফ":"ph","ব":"b","ভ":"bh","ম":"m","য":"j","র":"r","ল":"l","শ":"sh","ষ":"sh","স":"s","হ":"h","ৎ":"t","ং":"ng","ঃ":"h","ঁ":"n"};
const RV={"অ":"o","আ":"a","ই":"i","ঈ":"i","উ":"u","ঊ":"u","ঋ":"ri","এ":"e","ঐ":"oi","ও":"o","ঔ":"ou"};
const RK={"া":"a","ি":"i","ী":"i","ু":"u","ূ":"u","ৃ":"ri","ে":"e","ৈ":"oi","ো":"o","ৌ":"ou"};
PO.toBanglish=function(s){
 s=s.normalize("NFC").replace(/ক্ষ/g,"kkh").replace(/জ্ঞ/g,"gg");
 const D="০১২৩৪৫৬৭৮৯";let out="";const A=[...s];
 for(let i=0;i<A.length;i++){const c=A[i],n=A[i+1];
  if(c==="য"&&n==="়"){out+="y";i++;continue}if(c==="ড"&&n==="়"){out+="r";i++;continue}if(c==="ঢ"&&n==="়"){out+="rh";i++;continue}
  if(RC[c]!==undefined){out+=(c==="য"&&A[i-1]===H)?"y":RC[c];
   const word_end=!n||!/[\u0980-\u09FF]/.test(n);
   if(!word_end&&!RK[n]&&n!==H&&n!=="ং"&&n!=="ঃ"&&n!=="ঁ"&&c!=="ং"&&c!=="ঃ"&&c!=="ঁ"&&c!=="ৎ")out+="o";continue}
  if(RV[c]!==undefined){out+=RV[c];continue}
  if(RK[c]!==undefined){out+=RK[c];continue}
  if(c===H)continue;
  const d=D.indexOf(c);if(d>=0){out+=d;continue}
  if(c==="।"){out+=".";continue}
  out+=c}
 return out};
})();
