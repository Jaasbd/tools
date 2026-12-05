PO.tool("bangla-alphabet-chart",r=>{
const VW=[["অ","অজগর"],["আ","আম"],["ই","ইলিশ"],["ঈ","ঈগল"],["উ","উট"],["ঊ","ঊর্মি"],["ঋ","ঋষি"],["এ","একতারা"],["ঐ","ঐরাবত"],["ও","ওল"],["ঔ","ঔষধ"]];
const KR=[["া","আ-কার"],["ি","ই-কার"],["ী","ঈ-কার"],["ু","উ-কার"],["ূ","ঊ-কার"],["ৃ","ঋ-কার"],["ে","এ-কার"],["ৈ","ঐ-কার"],["ো","ও-কার"],["ৌ","ঔ-কার"]];
const CN=[["ক","কলম"],["খ","খরগোশ"],["গ","গরু"],["ঘ","ঘর"],["ঙ",""],["চ","চাঁদ"],["ছ","ছাতা"],["জ","জাহাজ"],["ঝ","ঝড়"],["ঞ",""],["ট","টাকা"],["ঠ","ঠোঁট"],["ড","ডাব"],["ঢ","ঢাক"],["ণ",""],["ত","তারা"],["থ","থালা"],["দ","দোয়াত"],["ধ","ধান"],["ন","নৌকা"],["প","পাখি"],["ফ","ফল"],["ব","বই"],["ভ","ভাত"],["ম","মাছ"],["য","যাঁতা"],["র","রং"],["ল","লাটিম"],["শ","শাপলা"],["ষ","ষাঁড়"],["স","সূর্য"],["হ","হাতি"],["ড়",""],["ঢ়",""],["য়",""],["ৎ",""],["ং",""],["ঃ",""],["ঁ",""]];
const EN="Apple,Ball,Cat,Dog,Egg,Fish,Goat,Hen,Ink,Jug,Kite,Lion,Mango,Nest,Orange,Parrot,Queen,Rose,Sun,Tiger,Umbrella,Van,Watch,Xylophone,Yak,Zebra".split(",");
let tab="bn";
r.innerHTML=`<div class="noprint"><div class="seg" id="s"><button data-v="bn" aria-pressed="true">Bangla</button><button data-v="en" aria-pressed="false">English</button></div> <button class="btn" id="pr" style="margin-left:8px">Print</button></div><div id="o"></div>`;
const card=(a,b,sz=44)=>`<div style="border:1.5px solid var(--line);border-radius:12px;text-align:center;padding:10px 4px;background:var(--surface);break-inside:avoid"><div style="font:700 ${sz}px/1.2 var(--bf)">${a}</div><div style="font-size:13px;color:var(--muted);min-height:1.4em">${b||"&nbsp;"}</div></div>`;
const grid=(items,min=96)=>`<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(${min}px,1fr));gap:10px">${items}</div>`;
const sec=(t,b)=>`<h2 style="font:700 19px var(--hf);margin:22px 0 10px">${t}</h2>${b}`;
function draw(){r.querySelector("#o").innerHTML=tab==="bn"?
 sec("স্বরবর্ণ (Vowels)",grid(VW.map(x=>card(x[0],x[1])).join("")))+sec("ব্যঞ্জনবর্ণ (Consonants and signs)",grid(CN.map(x=>card(x[0],x[1])).join("")))+sec("কার চিহ্ন (Vowel signs)",grid(KR.map(x=>card("ক"+x[0],x[1])).join("")))+sec("সংখ্যা (Digits)",grid([..."০১২৩৪৫৬৭৮৯"].map((d,i)=>card(d,String(i))).join(""),70))
 :sec("English alphabet",grid(EN.map((w,i)=>card(String.fromCharCode(65+i)+" "+String.fromCharCode(97+i),w)).join("")))+sec("Numbers",grid([..."0123456789"].map((d,i)=>card(d,"১২৩৪৫৬৭৮৯০".length&&"০১২৩৪৫৬৭৮৯"[i])).join(""),70))}
PO.seg(r.querySelector("#s"),v=>{tab=v;draw()});r.querySelector("#pr").onclick=()=>window.print();draw();
});
