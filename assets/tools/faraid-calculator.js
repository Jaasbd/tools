PO.tool("faraid-calculator",r=>{
const g=(a,b)=>b?g(b,a%b):a,fr=(n,d=1)=>{const k=g(Math.abs(n),d)||1;return[n/k,d/k]},add=(a,b)=>fr(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>fr(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>fr(a[0]*b[0],a[1]*b[1]),val=a=>a[0]/a[1],ZERO=[0,1];
const show=a=>a[0]===0?"0":a[1]===1?String(a[0]):a[0]+"/"+a[1];
const F=(id,l,v=0,mx=99,h="")=>`<div class="fld"><label for="${id}">${l}</label><input id="${id}" type="number" min="0" max="${mx}" value="${v}" inputmode="numeric">${h?`<small>${h}</small>`:""}</div>`;
r.innerHTML=`<h2 style="font:700 18px var(--hf);margin:0 0 10px">Estate (৳)</h2><div class="f">${F("est","Total property value",0,1e15)}${F("debt","Debts and funeral cost",0,1e15)}${F("will","Wasiyyah (will) amount",0,1e15,"Counted up to one third of what remains after debts.")}</div>
<h2 style="font:700 18px var(--hf);margin:20px 0 10px">Surviving relatives (number of each)</h2><div class="f">${F("h","Husband",0,1)}${F("w","Wives",0,4)}${F("s","Sons")}${F("d","Daughters")}${F("f","Father",0,1)}${F("m","Mother",0,1)}${F("b","Full brothers")}${F("z","Full sisters")}</div><div id="o"></div>
<p class="note">Covers spouse, children, parents and full siblings only, using the standard method with awl and radd. Grandparents, grandchildren and other relatives are not included. This is not a fatwa. Ask a qualified scholar before dividing property.</p>`;
const q=s=>r.querySelector(s),n=id=>Math.max(0,Math.floor(PO.val(q("#"+id))||0));
function calc(){
 let h=n("h"),w=n("w"),s=n("s"),d=n("d"),f=n("f"),m=n("m"),b=n("b"),z=n("z");
 if(h&&w){return{err:"Choose either husband or wives, not both."}}
 if(!(h||w||s||d||f||m||b||z))return null;
 const child=s+d>0;let sibs=b+z;
 const blocked=(s>0||f>0);if(blocked){b=z=0;sibs=0}
 const sh={};// group -> total share fraction
 if(h)sh.Husband=child?[1,4]:[1,2];
 if(w)sh.Wives=child?[1,8]:[1,4];
 const spouse=h||w;
 if(m){
  if(child||sibs>=2)sh.Mother=[1,6];
  else if(f&&spouse&&!child&&sibs===0){const rest=sub([1,1],sh.Husband||sh.Wives);sh.Mother=mul(rest,[1,3])}
  else sh.Mother=[1,3];}
 let resid=null;// who takes residue
 if(s>0){resid="children"}
 else{
  if(d>0)sh.Daughters=d===1?[1,2]:[2,3];
  if(f){if(child)sh.Father=[1,6];resid="father"}
  else if(sibs>0){
   if(d>0){resid="sibs"}
   else if(b>0){resid="sibs"}
   else sh.Sisters=z===1?[1,2]:[2,3];
  }}
 if(s>0&&f)sh.Father=[1,6];
 let tot=ZERO;Object.values(sh).forEach(x=>tot=add(tot,x));
 let note="";const out={};
 if(val(tot)>1){note="Shares exceeded the estate, so all fixed shares are reduced in the same proportion (awl).";Object.keys(sh).forEach(k=>out[k]=mul(sh[k],fr(tot[1],tot[0])));}
 else{Object.keys(sh).forEach(k=>out[k]=sh[k]);
  const rem=sub([1,1],tot);
  if(val(rem)>0){
   if(resid==="children"){const u=2*s+d,add2=(k,c)=>out[k]=add(out[k]||ZERO,mul(rem,fr(c,u)));if(s)add2("Sons",2*s);if(d)add2("Daughters",d)}
   else if(resid==="father")out.Father=add(out.Father||ZERO,rem);
   else if(resid==="sibs"){const u=2*b+z;if(b)out.Brothers=mul(rem,fr(2*b,u));if(z)out.Sisters=add(out.Sisters||ZERO,mul(rem,fr(z,u)))}
   else{// radd
    const keys=Object.keys(out).filter(k=>k!=="Husband"&&k!=="Wives");
    if(keys.length){let t2=ZERO;keys.forEach(k=>t2=add(t2,out[k]));const leftover=rem;keys.forEach(k=>out[k]=add(out[k],mul(leftover,fr(out[k][0]*t2[1],out[k][1]*t2[0]))));note="Remainder was returned to the heirs by blood in proportion to their shares (radd).";}
    else note="After the spouse's share, the remainder goes to other relatives or the public treasury. This tool does not cover them."}
  }}
 return{out,note,counts:{Husband:h,Wives:w,Sons:s,Daughters:d,Father:f,Mother:m,Brothers:b,Sisters:z},blocked:blocked&&(b||z||false),sibsIgnored:blocked&&(n("b")+n("z")>0)}}
function go(){
 const c=calc(),est=PO.val(q("#est"))||0,debt=PO.val(q("#debt"))||0,will0=PO.val(q("#will"))||0;
 if(!c){q("#o").innerHTML="";return}if(c.err){q("#o").innerHTML=`<div class="result bad">${c.err}</div>`;return}
 const net=Math.max(0,est-debt),will=Math.min(will0,net/3),dist=net-will;
 const rows=Object.keys(c.out).map(k=>{const cnt=c.counts[k]||1,tot=val(c.out[k])*dist;return`<tr><td>${k}${cnt>1?" ("+cnt+")":""}</td><td>${show(c.out[k])}</td><td>৳ ${PO.fmt(tot,0)}</td><td>${cnt>1?"৳ "+PO.fmt(tot/cnt,0):"-"}</td></tr>`}).join("");
 q("#o").innerHTML=`<div class="result"><div class="lbl">Amount to divide among heirs</div><div class="big">৳ ${PO.fmt(dist,0)}</div>${will0>net/3?`<p class="bad">Wasiyyah is limited to one third (৳ ${PO.fmt(net/3,0)}) unless heirs agree.</p>`:""}${c.sibsIgnored?'<p class="bad">Siblings receive nothing when there is a son or a father.</p>':""}${c.note?`<p>${c.note}</p>`:""}
 <div class="scroll"><table class="t"><tr><th>Heir</th><th>Share</th><th>Total</th><th>Each</th></tr>${rows}</table></div></div>`}
PO.live(r,go);
});
