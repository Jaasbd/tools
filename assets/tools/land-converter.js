PO.tool("land-converter",(r,cfg)=>{
const L=cfg.land||{katha_sqft:720,bigha_katha:20};
r.innerHTML=`<div class="f"><div class="fld"><label for="v">Value</label><input id="v" inputmode="decimal" value="1"></div><div class="fld"><label for="u">Unit</label><select id="u"></select></div><div class="fld"><label for="k">1 katha equals (sq ft)</label><input id="k" inputmode="decimal" value="${L.katha_sqft}"><small>Common in Dhaka: 720. Use the size in your deed.</small></div></div><div id="o"></div>
<p class="note">1 bigha is ${L.bigha_katha} katha here. 1 decimal (shotok) is 435.6 sq ft. 1 ojut is one hundredth of a decimal.</p>`;
const q=s=>r.querySelector(s);
const units=k=>[["Square feet",1],["Square meter",10.7639104],["Square yard",9],["Katha",k],["Bigha",k*L.bigha_katha],["Decimal (shotok)",435.6],["Ojut",4.356],["Acre",43560],["Hectare",107639.104]];
const sel=q("#u");sel.innerHTML=units(720).map((u,i)=>`<option value="${i}">${u[0]}</option>`).join("");
function go(){const v=PO.val(q("#v")),k=PO.val(q("#k"));if(!(v>=0)||!(k>0)){q("#o").innerHTML="";return}
 const U=units(k),sq=v*U[+sel.value][1];
 q("#o").innerHTML=`<div class="kv">${U.map((u,i)=>`<div style="${i===+sel.value?"border-color:var(--teal)":""}"><b>${PO.fmt(sq/u[1],u[1]>=1000?4:u[1]>=100?3:2)}</b><span>${u[0]}</span></div>`).join("")}</div>`}
PO.live(r,go);
});
