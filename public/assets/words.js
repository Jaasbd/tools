(function(){
const PO=window.PO=window.PO||{tools:{}};
const BN="শূন্য,এক,দুই,তিন,চার,পাঁচ,ছয়,সাত,আট,নয়,দশ,এগারো,বারো,তেরো,চৌদ্দ,পনেরো,ষোল,সতেরো,আঠারো,ঊনিশ,বিশ,একুশ,বাইশ,তেইশ,চব্বিশ,পঁচিশ,ছাব্বিশ,সাতাশ,আটাশ,ঊনত্রিশ,ত্রিশ,একত্রিশ,বত্রিশ,তেত্রিশ,চৌত্রিশ,পঁয়ত্রিশ,ছত্রিশ,সাঁইত্রিশ,আটত্রিশ,ঊনচল্লিশ,চল্লিশ,একচল্লিশ,বিয়াল্লিশ,তেতাল্লিশ,চুয়াল্লিশ,পঁয়তাল্লিশ,ছেচল্লিশ,সাতচল্লিশ,আটচল্লিশ,ঊনপঞ্চাশ,পঞ্চাশ,একান্ন,বাহান্ন,তিপ্পান্ন,চুয়ান্ন,পঞ্চান্ন,ছাপ্পান্ন,সাতান্ন,আটান্ন,ঊনষাট,ষাট,একষট্টি,বাষট্টি,তেষট্টি,চৌষট্টি,পঁয়ষট্টি,ছেষট্টি,সাতষট্টি,আটষট্টি,ঊনসত্তর,সত্তর,একাত্তর,বাহাত্তর,তিয়াত্তর,চুয়াত্তর,পঁচাত্তর,ছিয়াত্তর,সাতাত্তর,আটাত্তর,ঊনআশি,আশি,একাশি,বিরাশি,তিরাশি,চুরাশি,পঁচাশি,ছিয়াশি,সাতাশি,আটাশি,ঊননব্বই,নব্বই,একানব্বই,বিরানব্বই,তিরানব্বই,চুরানব্বই,পঁচানব্বই,ছিয়ানব্বই,সাতানব্বই,আটানব্বই,নিরানব্বই".split(",");
const E1="Zero,One,Two,Three,Four,Five,Six,Seven,Eight,Nine,Ten,Eleven,Twelve,Thirteen,Fourteen,Fifteen,Sixteen,Seventeen,Eighteen,Nineteen".split(",");
const E10=",,Twenty,Thirty,Forty,Fifty,Sixty,Seventy,Eighty,Ninety".split(",");
const e100=n=>n<20?E1[n]:E10[Math.floor(n/10)]+(n%10?"-"+E1[n%10]:"");
function split(n){const cr=Math.floor(n/1e7);n%=1e7;const lk=Math.floor(n/1e5);n%=1e5;const th=Math.floor(n/1e3);n%=1e3;const h=Math.floor(n/100);return{cr,lk,th,h,r:n%100}}
function bnInt(n){if(!n)return BN[0];const s=split(n),o=[];
 if(s.cr)o.push(bnInt(s.cr)+" কোটি");if(s.lk)o.push(BN[s.lk]+" লাখ");if(s.th)o.push(BN[s.th]+" হাজার");if(s.h)o.push(BN[s.h]+" শত");if(s.r)o.push(BN[s.r]);return o.join(" ")}
function enInt(n){if(!n)return E1[0];const s=split(n),o=[];
 if(s.cr)o.push(enInt(s.cr)+" Crore");if(s.lk)o.push(e100(s.lk)+" Lakh");if(s.th)o.push(e100(s.th)+" Thousand");if(s.h)o.push(E1[s.h]+" Hundred");if(s.r)o.push(e100(s.r));return o.join(" ")}
PO.bnInt=bnInt;PO.enInt=enInt;
PO.taka=function(raw){
 const s=String(raw||"").replace(/[০-৯]/g,d=>"০১২৩৪৫৬৭৮৯".indexOf(d)).replace(/[,\s৳]|tk|taka/gi,"");
 if(!/^\d*\.?\d*$/.test(s)||s===""||s===".")return null;
 const [i="0",f=""]=s.split(".");if(i.length>14)return{err:"Amount is too large. Use up to 14 digits."};
 const t=parseInt(i||"0",10),p=parseInt((f+"00").slice(0,2),10);
 let bn,en;
 if(!t&&!p){bn="শূন্য টাকা মাত্র";en="Taka Zero Only";}
 else{
  bn=(t?bnInt(t)+" টাকা":"")+(t&&p?" ":"")+(p?bnInt(p)+" পয়সা":"")+" মাত্র";
  en="Taka "+(t?enInt(t):"")+(p?(t?" and ":"")+enInt(p)+" Paisa":"")+" Only";
 }
 return{bn,en,t,p};
};
})();
