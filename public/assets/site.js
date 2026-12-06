(function(){
const PO=window.PO=window.PO||{tools:{}};
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
PO.esc=esc;
PO.bnDigits=s=>String(s).replace(/[0-9]/g,d=>"০১২৩৪৫৬৭৮৯"[d]);
PO.enDigits=s=>String(s).replace(/[০-৯]/g,d=>"০১২৩৪৫৬৭৮৯".indexOf(d));
PO.fmt=(n,d=2)=>isFinite(n)?Number(n).toLocaleString("en-IN",{minimumFractionDigits:d,maximumFractionDigits:d}):"-";
PO.val=el=>{const v=parseFloat(PO.enDigits(el.value).replace(/,/g,""));return isFinite(v)?v:NaN};
PO.copy=async(t,btn)=>{try{await navigator.clipboard.writeText(t)}catch(e){const a=document.createElement("textarea");a.value=t;document.body.append(a);a.select();try{document.execCommand("copy")}catch(_){}a.remove()}
 if(btn){const o=btn.textContent;btn.textContent="Copied";setTimeout(()=>btn.textContent=o,1200)}};
PO.tool=(slug,fn)=>{PO.tools[slug]=fn};
PO.seg=(el,cb)=>{el.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;el.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed",x===b));cb(b.dataset.v)})};
PO.live=(root,fn)=>{root.addEventListener("input",fn);root.addEventListener("change",fn);fn()};
PO.run=async()=>{const root=$("#tool");if(!root)return;let d={},c={};
 try{d=await (await fetch("/assets/rates-default.json")).json()}catch(e){}
 try{const r=await fetch("/api/config");if(r.ok)c=await r.json()}catch(e){}
 const cfg=Object.assign({},d,c.rates||{});const f=PO.tools[root.dataset.slug]||PO.tools["*"];
 if(f){root.innerHTML="";f(root,cfg,c)}};
/* theme */
const setTheme=t=>{document.documentElement.dataset.theme=t;try{localStorage.setItem("po-theme",t)}catch(e){}};
const toggleTheme=()=>setTheme(document.documentElement.dataset.theme==="dark"?"light":"dark");
/* mega menu */
const mega=$("#mega"),tb=$(".tools-btn"),dt=$("#dock-tools");
function megaSet(o){if(!mega)return;mega.hidden=!o;[tb,dt].forEach(b=>b&&b.setAttribute("aria-expanded",o))}
function megaToggle(){megaSet(mega.hidden)}
/* palette */
const dlg=$("#palette"),q=$("#q"),res=$("#res");let idx=null,sel=0,cur=[];
async function load(){if(idx)return;try{idx=await (await fetch("/assets/search-index.json")).json()}catch(e){idx=[]}}
function render(){const w=q.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
 cur=(w.length?idx.filter(x=>{const h=(x.n+" "+x.k+" "+x.c).toLowerCase();return w.every(t=>h.includes(t))}):idx).slice(0,8);
 if(sel>=cur.length)sel=0;
 res.innerHTML=cur.length?cur.map((x,i)=>`<li class="${i===sel?"on":""}"><a href="${x.u}">${esc(x.n)}<small>${esc(x.c)}</small></a></li>`).join(""):'<li style="padding:14px">No tool matches. Try a shorter word like "tax" or "age".</li>'}
async function openSearch(){megaSet(false);await load();if(!dlg.open)dlg.showModal();q.value="";sel=0;render();q.focus()}
if(dlg){q.addEventListener("input",()=>{sel=0;render()});
 q.addEventListener("keydown",e=>{if(e.key==="ArrowDown"){sel=Math.min(sel+1,cur.length-1);render();e.preventDefault()}else if(e.key==="ArrowUp"){sel=Math.max(sel-1,0);render();e.preventDefault()}else if(e.key==="Enter"&&cur[sel]){location.href=cur[sel].u}});
 dlg.addEventListener("click",e=>{if(e.target===dlg)dlg.close()})}
document.addEventListener("keydown",e=>{
 if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==="k"){e.preventDefault();openSearch()}
 else if(e.key==="/"&&!/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)){e.preventDefault();openSearch()}
 else if(e.key==="Escape")megaSet(false)});
document.addEventListener("click",e=>{if(mega&&!mega.hidden&&!e.target.closest("#mega,.tools-btn,#dock-tools"))megaSet(false);
 const b=e.target.closest("[data-act]");if(!b)return;const a=b.dataset.act;
 if(a==="tools")megaToggle();else if(a==="search")openSearch();else if(a==="theme")toggleTheme()});
/* home demo */
function demo(){const i=$("#demo-in");if(!i||!PO.taka)return;const o=$("#demo-out");
 const go=()=>{const r=PO.taka(i.value);o.innerHTML=!r?"Type an amount to see it in words.":r.err?esc(r.err):`<span>${esc(r.bn)}</span><b>English</b><span>${esc(r.en)}</span>`};
 i.addEventListener("input",go);go()}
document.addEventListener("DOMContentLoaded",()=>{demo();PO.run()});
})();
