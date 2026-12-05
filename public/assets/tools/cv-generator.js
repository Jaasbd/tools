PO.tool("cv-generator",r=>{
const F=(id,l,v="",a=0,h="")=>`<div class="fld"><label for="${id}">${l}</label>${a?`<textarea id="${id}" style="min-height:96px">${PO.esc(v)}</textarea>`:`<input id="${id}" value="${PO.esc(v)}" autocomplete="off">`}${h?`<small>${h}</small>`:""}</div>`;
r.innerHTML=`<div class="noprint"><div class="f">${F("n","Full name","Your Name")}${F("t","Job title","Sales Executive")}${F("p","Mobile","01XXXXXXXXX")}${F("e","Email","name@example.com")}</div>${F("a","Address","Dhaka, Bangladesh")}${F("s","Short summary","A hard-working and reliable professional looking for a role where I can grow.",1)}
${F("ed","Education","B.Sc. in Computer Science, National University, 2024\nHSC, Dhaka College, 2020",1,"One item per line.")}${F("ex","Experience","Sales Executive, ABC Ltd., 2024 to present\nIntern, XYZ Ltd., 2023",1,"One item per line.")}<div class="f">${F("sk","Skills","MS Office\nCommunication\nSales",1,"One per line.")}${F("lg","Languages","Bangla (native)\nEnglish (good)",1,"One per line.")}</div>
<div class="acts"><button class="btn" id="pr">Print or save PDF</button></div></div>
<div id="cv" style="margin-top:18px;border:1px solid var(--line);border-radius:12px;padding:28px;background:#fff;color:#111;font-family:var(--bf)"></div>`;
const q=s=>r.querySelector(s),L=id=>q("#"+id).value.split("\n").map(x=>x.trim()).filter(Boolean);
const sec=(t,items)=>items.length?`<h3 style="font:700 15px var(--hf);color:#0b6b78;border-bottom:2px solid #00e5ee;padding-bottom:3px;margin:18px 0 8px">${t}</h3>${items}`:"";
const ul=a=>a.length?`<ul style="margin:0;padding-left:18px">${a.map(x=>`<li>${PO.esc(x)}</li>`).join("")}</ul>`:"";
function go(){const v=id=>PO.esc(q("#"+id).value.trim());
 q("#cv").innerHTML=`<div style="border-left:6px solid #e5202e;padding-left:14px"><div style="font:700 30px/1.15 var(--hf)">${v("n")}</div><div style="font-size:17px;color:#444">${v("t")}</div></div><p style="margin:12px 0 0;font-size:14.5px;color:#333">${[v("p"),v("e"),v("a")].filter(Boolean).join(" &nbsp;|&nbsp; ")}</p>`
 +sec("Summary",v("s")?`<p style="margin:0">${v("s")}</p>`:"")+sec("Experience",ul(L("ex")))+sec("Education",ul(L("ed")))+sec("Skills",ul(L("sk")))+sec("Languages",ul(L("lg")))}
r.addEventListener("input",go);q("#pr").onclick=()=>window.print();go();
});
