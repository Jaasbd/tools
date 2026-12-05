PO.tool("gold-vori-converter",r=>{
const G={vori:11.664,ana:11.664/16,roti:11.664/96,point:11.664/960,gram:1,tola:11.6638,ounce:31.1035,kg:1000};
const N={vori:"Vori (bhori)",ana:"Ana",roti:"Roti",point:"Point",gram:"Gram",tola:"Tola",ounce:"Troy ounce",kg:"Kilogram"};
r.innerHTML=`<div class="f"><div class="fld"><label for="v">Weight</label><input id="v" inputmode="decimal" value="1"></div><div class="fld"><label for="u">Unit</label><select id="u">${Object.keys(G).map(k=>`<option value="${k}">${N[k]}</option>`).join("")}</select></div></div><div id="o"></div>
<h2 style="font:700 18px var(--hf);margin:22px 0 10px">Price estimate</h2><div class="f"><div class="fld"><label for="p">Gold price per vori (৳)</label><input id="p" inputmode="decimal" placeholder="Enter today's price"></div><div class="fld"><label for="mc">Making charge (%)</label><input id="mc" inputmode="decimal" value="0"></div></div><div id="o2"></div>
<p class="note">1 vori = 16 ana = 96 roti = 960 point = 11.664 g. Prices change daily, so enter the current rate from a trusted jeweller or the Bajus rate list.</p>`;
const q=s=>r.querySelector(s);
function go(){const v=PO.val(q("#v")),u=q("#u").value;if(!(v>=0)){q("#o").innerHTML="";q("#o2").innerHTML="";return}
 const gr=v*G[u];q("#o").innerHTML=`<div class="kv">${Object.keys(G).map(k=>`<div style="${k===u?"border-color:var(--teal)":""}"><b>${PO.fmt(gr/G[k],k==="gram"||k==="kg"||k==="ounce"?3:k==="point"||k==="roti"?2:4)}</b><span>${N[k]}</span></div>`).join("")}</div>`;
 const p=PO.val(q("#p")),mc=PO.val(q("#mc"))||0;if(p>0){const base=gr/G.vori*p,mk=base*mc/100;q("#o2").innerHTML=`<div class="result"><div class="lbl">Estimated total</div><div class="big">৳ ${PO.fmt(base+mk,0)}</div><div class="kv"><div><b>৳ ${PO.fmt(base,0)}</b><span>Gold value</span></div><div><b>৳ ${PO.fmt(mk,0)}</b><span>Making charge</span></div></div></div>`}else q("#o2").innerHTML=""}
PO.live(r,go);
});
