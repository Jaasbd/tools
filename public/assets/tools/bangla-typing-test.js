PO.tool("bangla-typing-test",r=>{
const TX={bn:["আমাদের দেশের নাম বাংলাদেশ। এখানে অনেক নদী আছে এবং মানুষ খুব পরিশ্রমী। সকালে সূর্য ওঠে আর পাখিরা গান গায়।","প্রতিদিন কিছুক্ষণ বই পড়লে মন ভালো থাকে এবং নতুন কিছু শেখা যায়। ভালো অভ্যাস ধীরে ধীরে জীবন বদলে দেয়।","গ্রামের পথে ধানের খেত দুলছে। বিকেলে ছেলেমেয়েরা মাঠে খেলে, আর বড়রা চায়ের দোকানে গল্প করে।"],
 en:["Practice a little every day and your typing will improve. Keep your eyes on the text and let your fingers find the keys.","A calm morning by the river is a good time to read a book, drink tea and plan the day ahead.","Typing fast is useful, but typing correctly matters more. Slow down a little and build a steady rhythm."]};
let lang="bn",target="",t0=0,timer=null,left=60,done=false;
r.innerHTML=`<div class="seg" id="s"><button data-v="bn" aria-pressed="true">Bangla</button><button data-v="en" aria-pressed="false">English</button></div>
<div class="result" style="margin:0"><div class="lbl">Type this text</div><div class="words" id="tg" style="margin-top:6px"></div></div>
<div class="fld" style="margin-top:14px"><label for="in">Start typing. The 60-second timer begins with your first key.</label><textarea id="in" style="min-height:120px" autocomplete="off" autocapitalize="off" spellcheck="false"></textarea></div>
<div class="kv"><div><b id="tm">60</b><span>Seconds left</span></div><div><b id="w">0</b><span>Words per minute</span></div><div><b id="ac">100%</b><span>Accuracy</span></div></div>
<div class="acts"><button class="btn" id="rs">New test</button></div><div id="o" aria-live="polite"></div>`;
const q=s=>r.querySelector(s);
function stats(){const v=[...q("#in").value],T=[...target];let ok=0;v.forEach((c,i)=>{if(c===T[i])ok++});
 const el=Math.max((Date.now()-t0)/60000,1/60),wpm=t0?Math.round(ok/5/el):0,acc=v.length?Math.round(ok/v.length*100):100;return{ok,wpm,acc,typed:v.length}}
function paint(){const v=[...q("#in").value],T=[...target];q("#tg").innerHTML=T.map((c,i)=>i<v.length?`<span style="color:${v[i]===c?"var(--teal)":"var(--red)"};${v[i]===c?"":"text-decoration:underline"}">${PO.esc(c)}</span>`:PO.esc(c)).join("")}
function finish(){done=true;clearInterval(timer);q("#in").disabled=true;const s=stats();q("#w").textContent=s.wpm;q("#ac").textContent=s.acc+"%";q("#o").innerHTML=`<div class="result"><div class="lbl">Your result</div><div class="big">${s.wpm} WPM</div><p>${s.acc}% accurate. ${s.ok} correct characters out of ${s.typed} typed.</p></div>`}
function reset(){clearInterval(timer);t0=0;left=60;done=false;const L=TX[lang];target=L[Math.floor(Math.random()*L.length)];q("#in").value="";q("#in").disabled=false;q("#tm").textContent=60;q("#w").textContent=0;q("#ac").textContent="100%";q("#o").innerHTML="";paint();}
q("#in").addEventListener("input",()=>{if(done)return;if(!t0){t0=Date.now();timer=setInterval(()=>{left--;q("#tm").textContent=left;if(left<=0)finish()},1000)}
 paint();const s=stats();q("#w").textContent=s.wpm;q("#ac").textContent=s.acc+"%";if([...q("#in").value].length>=[...target].length)finish()});
PO.seg(q("#s"),v=>{lang=v;reset()});q("#rs").onclick=reset;reset();
});
