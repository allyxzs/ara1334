"""Trilingual page for ARA 1334 (EN default, PT, ES) — salmon writing desk."""

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1334 — Literature Atelier</title>
<style>
*{box-sizing:border-box}
body{margin:0;font-family:Georgia,'Times New Roman',serif;color:#fff1ec;
background:radial-gradient(900px 520px at 8% -10%,#7c2d24,transparent),
radial-gradient(820px 520px at 112% 108%,#5b2333,transparent),
linear-gradient(160deg,#241210,#160b0a 70%)}
.wrap{max-width:1180px;margin:auto;padding:22px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;gap:6px;flex-wrap:wrap;background:rgba(255,241,236,.08);
border:1px solid rgba(250,128,114,.35);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill strong{padding:8px 12px;letter-spacing:.06em}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;
color:#ffd9d2;font-weight:700;cursor:pointer;font-family:system-ui,sans-serif}
.pill button.on{background:linear-gradient(90deg,#fa8072,#fb923c);color:#2a100c}
h1{font-size:clamp(32px,5.4vw,56px);margin:20px 0 4px;font-weight:700}
h1 em{color:#fa8072;font-style:italic}
.sub{color:#f0c4ba;max-width:760px;line-height:1.6;font-size:17px}
.grid{display:grid;grid-template-columns:1.15fr 1fr;gap:20px;margin-top:24px}
@media(max-width:900px){.grid{grid-template-columns:1fr}}
.desk{position:relative;min-height:470px;border-radius:28px;padding:26px;overflow:hidden;
background:linear-gradient(150deg,rgba(124,45,36,.55),rgba(255,241,236,.05));
border:1px solid rgba(250,128,114,.35);backdrop-filter:blur(14px)}
.desk h2{margin:0 0 6px;font-size:15px;letter-spacing:.22em;text-transform:uppercase;
color:#ffb4a6;font-family:system-ui,sans-serif}
.sheet{position:absolute;width:min(430px,86%);background:linear-gradient(175deg,#fff8ef,#f7e8d5);
color:#3a211a;border-radius:6px;padding:22px 24px;box-shadow:0 24px 50px rgba(0,0,0,.5);
background-image:repeating-linear-gradient(#fff8ef 0 27px,#f3ddc8 27px 28px)}
.sheet small{font-family:system-ui,sans-serif;letter-spacing:.18em;text-transform:uppercase;
color:#c2503f;font-weight:800;font-size:11px}
.sheet p{margin:8px 0 0;line-height:1.55}
.sheet .big{font-size:26px;font-style:italic;line-height:1.3}
.sheet::before{content:"";position:absolute;top:-12px;left:50%;transform:translateX(-50%) rotate(-2deg);
width:110px;height:24px;background:rgba(250,128,114,.55);border-radius:3px}
.s1{left:6%;top:86px;transform:rotate(-3.5deg);z-index:3}
.s2{right:4%;top:150px;transform:rotate(2.6deg);z-index:2}
.s3{left:16%;bottom:26px;transform:rotate(-1.2deg);z-index:4;width:min(480px,88%)}
@media(max-width:640px){.desk{min-height:0}.sheet{position:relative;left:auto;right:auto;top:auto;bottom:auto;
width:100%;margin-top:18px}.s1{transform:rotate(-1.4deg)}.s2{transform:rotate(1.1deg)}.s3{transform:rotate(-.6deg)}}
.card{background:rgba(255,241,236,.06);border:1px solid rgba(250,128,114,.3);
border-radius:26px;padding:24px;backdrop-filter:blur(14px)}
.card h2{margin:0 0 16px;font-size:22px}
label{display:block;font-family:system-ui,sans-serif;font-size:12px;font-weight:800;
letter-spacing:.12em;text-transform:uppercase;color:#ffb4a6;margin:14px 0 6px}
input,select,textarea{width:100%;border-radius:14px;border:1px solid rgba(250,128,114,.4);
background:rgba(22,11,10,.75);color:#fff1ec;padding:12px 14px;font-size:16px;font-family:inherit}
.row{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media(max-width:520px){.row{grid-template-columns:1fr}}
.btn{border:0;border-radius:999px;padding:14px 28px;font-weight:800;font-size:16px;margin-top:20px;
background:linear-gradient(90deg,#fa8072,#fb923c);color:#2a100c;cursor:pointer;width:100%}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin-top:20px}
.kpi{background:rgba(255,241,236,.06);border:1px solid rgba(250,128,114,.3);border-radius:20px;padding:16px}
.kpi b{font-size:30px;display:block;color:#ffb4a6}
.kpi span{color:#f0c4ba;font-size:12px;text-transform:uppercase;letter-spacing:.08em;
font-family:system-ui,sans-serif}
.slips{display:flex;flex-wrap:wrap;gap:12px;margin-top:14px}
.slip{background:linear-gradient(175deg,#fff8ef,#f7e8d5);color:#3a211a;border-radius:5px;
padding:14px 18px;font-style:italic;box-shadow:0 12px 26px rgba(0,0,0,.4)}
.slip:nth-child(odd){transform:rotate(-1.6deg)}.slip:nth-child(even){transform:rotate(1.3deg)}
.cols{display:grid;grid-template-columns:1fr 1.25fr;gap:20px;margin-top:20px}
@media(max-width:900px){.cols{grid-template-columns:1fr}}
.item{padding:13px 16px;border-radius:16px;background:rgba(255,241,236,.05);
border:1px solid rgba(250,128,114,.22);margin-top:10px;line-height:1.55}
.item b{color:#ffb4a6}.item .meta{font-family:system-ui,sans-serif;font-size:12px;color:#f0c4ba;
text-transform:uppercase;letter-spacing:.08em}
.check label{display:flex;gap:12px;align-items:flex-start;text-transform:none;letter-spacing:0;
font-size:16px;font-family:Georgia,serif;color:#fff1ec;font-weight:400;cursor:pointer}
.check input{width:auto;margin-top:4px;accent-color:#fa8072}
.note{color:#e8b3a8;font-size:14.5px;line-height:1.65;margin-top:20px}
#msg{min-height:22px;color:#ffb4a6;font-family:system-ui,sans-serif}
</style></head><body><div class="wrap">
<header><div class="pill"><strong>ARA 1334 · 13xx</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="desk"><h2 data-i18n="desk"></h2>
<div class="sheet s1"><small data-i18n="sheet_title"></small><p class="big" id="sh-title">…</p><p id="sh-inspired"></p></div>
<div class="sheet s2"><small data-i18n="sheet_structure"></small><p id="sh-structure">…</p></div>
<div class="sheet s3"><small data-i18n="sheet_today"></small><p id="sh-today">…</p></div>
</section>
<section class="card"><h2 data-i18n="form_title"></h2>
<div class="row"><div><label data-i18n="work"></label><input id="f-work" value="Dom Casmurro"></div>
<div><label data-i18n="author"></label><input id="f-author" value="Machado de Assis"></div></div>
<label data-i18n="theme"></label><input id="f-theme" value="jealousy and unreliable memory in a coastal town">
<div class="row"><div><label data-i18n="form"></label><select id="f-form">
<option value="short_story" data-i18n="f_short_story"></option>
<option value="novella" data-i18n="f_novella" selected></option>
<option value="play" data-i18n="f_play"></option>
<option value="essay" data-i18n="f_essay"></option>
<option value="collection" data-i18n="f_collection"></option></select></div>
<div><label data-i18n="tone"></label><select id="f-tone">
<option value="lyrical" data-i18n="t_lyrical"></option>
<option value="ironic" data-i18n="t_ironic"></option>
<option value="dark" data-i18n="t_dark"></option>
<option value="hopeful" data-i18n="t_hopeful"></option>
<option value="playful" data-i18n="t_playful"></option>
<option value="melancholic" data-i18n="t_melancholic" selected></option></select></div></div>
<label data-i18n="constraints"></label>
<textarea id="f-constraints" rows="2">first-person narrator; letters as documents</textarea>
<p class="note" style="margin-top:6px" data-i18n="constraints_hint"></p>
<div class="row"><div><label data-i18n="days"></label><input id="f-days" type="number" min="1" max="90" value="14"></div>
<div><label data-i18n="minutes"></label><input id="f-minutes" type="number" min="15" max="240" value="45"></div></div>
<button class="btn" id="run" data-i18n="create"></button><p id="msg"></p>
</section></div>
<div class="kpis">
<div class="kpi"><span data-i18n="k_words"></span><b id="k-words">–</b></div>
<div class="kpi"><span data-i18n="k_perday"></span><b id="k-perday">–</b></div>
<div class="kpi"><span data-i18n="k_units"></span><b id="k-units">–</b></div>
<div class="kpi"><span data-i18n="k_days"></span><b id="k-days">–</b></div>
</div>
<section class="card" style="margin-top:20px"><h2 data-i18n="titles"></h2><div class="slips" id="titles"></div></section>
<div class="cols">
<section class="card"><h2 data-i18n="structure"></h2><div id="structure"></div></section>
<section class="card"><h2 data-i18n="daily"></h2><div id="daily"></div></section>
</div>
<section class="card check" style="margin-top:20px"><h2 data-i18n="checklist"></h2><div id="checklist"></div></section>
<p class="note" data-i18n="limits"></p>
</div>
<script>
const I18N={
en:{title:"Literature Atelier",subtitle:"A salmon writing desk for literature-inspired projects: give it a work, an author or a theme, a form and a tone, and it lays out title ideas, a structure with narrative functions, daily prompts, word goals and a revision checklist — locally, on your machine only.",
desk:"The writing desk",sheet_title:"Working title",sheet_structure:"Structure at a glance",sheet_today:"Today's prompt",
form_title:"Start a project",work:"Inspiring work",author:"Author",theme:"Theme",form:"Form",tone:"Tone",
f_short_story:"Short story",f_novella:"Novella",f_play:"Play",f_essay:"Essay",f_collection:"Collection",
t_lyrical:"Lyrical",t_ironic:"Ironic",t_dark:"Dark",t_hopeful:"Hopeful",t_playful:"Playful",t_melancholic:"Melancholic",
constraints:"Constraints",constraints_hint:"Separate constraints with semicolons (up to 6).",
days:"Days",minutes:"Minutes per session",create:"Lay out the project",
k_words:"Total words",k_perday:"Words / day",k_units:"Units",k_days:"Days",
titles:"Title ideas",structure:"Structure",daily:"Daily prompts",checklist:"Revision checklist",
day:"Day",words:"words",min:"min",ok:"Project laid out on the desk.",err:"Could not create the plan: ",
limits:"Honest limits: the plan is generated by local rules from your inputs — it does not write the work, read the inspiring book for you, or replace human reading and editing. When inspired by existing literature, transform rather than copy and respect copyright: keep quotations minimal and attributed."},
pt:{title:"Ateliê de Literatura",subtitle:"Uma mesa de escrita salmão para projetos inspirados em literatura: informe uma obra, um autor ou um tema, uma forma e um tom, e ele dispõe ideias de título, estrutura com funções narrativas, prompts diários, metas de palavras e checklist de revisão — localmente, só na sua máquina.",
desk:"A mesa de escrita",sheet_title:"Título de trabalho",sheet_structure:"Estrutura num olhar",sheet_today:"Prompt de hoje",
form_title:"Comece um projeto",work:"Obra inspiradora",author:"Autor",theme:"Tema",form:"Forma",tone:"Tom",
f_short_story:"Conto",f_novella:"Romance curto",f_play:"Peça",f_essay:"Ensaio",f_collection:"Coletânea",
t_lyrical:"Lírico",t_ironic:"Irônico",t_dark:"Sombrio",t_hopeful:"Esperançoso",t_playful:"Lúdico",t_melancholic:"Melancólico",
constraints:"Restrições",constraints_hint:"Separe as restrições com ponto e vírgula (até 6).",
days:"Dias",minutes:"Minutos por sessão",create:"Dispor o projeto na mesa",
k_words:"Palavras no total",k_perday:"Palavras / dia",k_units:"Unidades",k_days:"Dias",
titles:"Ideias de título",structure:"Estrutura",daily:"Prompts diários",checklist:"Checklist de revisão",
day:"Dia",words:"palavras",min:"min",ok:"Projeto disposto na mesa.",err:"Não foi possível criar o plano: ",
limits:"Limites honestos: o plano é gerado por regras locais a partir das suas entradas — ele não escreve a obra, não lê o livro inspirador por você nem substitui leitura e edição humanas. Ao se inspirar em literatura existente, transforme em vez de copiar e respeite direitos autorais: citações mínimas e atribuídas."},
es:{title:"Taller de Literatura",subtitle:"Un escritorio salmón para proyectos inspirados en literatura: dale una obra, un autor o un tema, una forma y un tono, y dispone ideas de título, estructura con funciones narrativas, prompts diarios, metas de palabras y lista de revisión — localmente, solo en tu máquina.",
desk:"El escritorio",sheet_title:"Título de trabajo",sheet_structure:"Estructura de un vistazo",sheet_today:"Prompt de hoy",
form_title:"Empieza un proyecto",work:"Obra inspiradora",author:"Autor",theme:"Tema",form:"Forma",tone:"Tono",
f_short_story:"Cuento",f_novella:"Novela corta",f_play:"Obra de teatro",f_essay:"Ensayo",f_collection:"Colección",
t_lyrical:"Lírico",t_ironic:"Irónico",t_dark:"Oscuro",t_hopeful:"Esperanzador",t_playful:"Lúdico",t_melancholic:"Melancólico",
constraints:"Restricciones",constraints_hint:"Separa las restricciones con punto y coma (hasta 6).",
days:"Días",minutes:"Minutos por sesión",create:"Disponer el proyecto",
k_words:"Palabras en total",k_perday:"Palabras / día",k_units:"Unidades",k_days:"Días",
titles:"Ideas de título",structure:"Estructura",daily:"Prompts diarios",checklist:"Lista de revisión",
day:"Día",words:"palabras",min:"min",ok:"Proyecto dispuesto en el escritorio.",err:"No se pudo crear el plan: ",
limits:"Límites honestos: el plan se genera con reglas locales a partir de tus entradas — no escribe la obra, no lee el libro inspirador por ti ni sustituye la lectura y la edición humanas. Al inspirarte en literatura existente, transforma en vez de copiar y respeta los derechos de autor: citas mínimas y atribuidas."}};
let lang=localStorage.getItem("ara1334-lang")||"en"; if(!I18N[lang])lang="en";
let plan=null;
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function input(){return{lang:lang,
 inspiration:{work:$("f-work").value,author:$("f-author").value,theme:$("f-theme").value},
 form:$("f-form").value,tone:$("f-tone").value,
 constraints:$("f-constraints").value,
 days:parseInt($("f-days").value,10),session_minutes:parseInt($("f-minutes").value,10)};}
function render(){if(!plan)return;const t=I18N[lang],p=plan;
 $("sh-title").textContent=p.title_ideas[0];
 $("sh-inspired").textContent=p.inspiration.label+" · "+p.form_label+" · "+p.tone_label;
 $("sh-structure").textContent=p.structure.map(u=>u.n+". "+u.title.split(" — ")[1]).join("  ·  ");
 $("sh-today").textContent=p.daily_prompts[0].prompt;
 $("k-words").textContent=p.totals.total_words.toLocaleString();
 $("k-perday").textContent=p.totals.words_per_day.toLocaleString();
 $("k-units").textContent=p.totals.units; $("k-days").textContent=p.days;
 $("titles").innerHTML=p.title_ideas.map(x=>'<div class="slip">'+esc(x)+"</div>").join("");
 $("structure").innerHTML=p.structure.map(u=>'<div class="item"><b>'+esc(u.title)+'</b> <span class="meta">'+
   u.target_words.toLocaleString()+" "+t.words+"</span><br>"+esc(u.function)+"</div>").join("");
 $("daily").innerHTML=p.daily_prompts.map(d=>'<div class="item"><span class="meta">'+t.day+" "+d.day+" · "+d.date+
   " · "+esc(d.phase_label)+" · "+d.target_words.toLocaleString()+" "+t.words+" / "+d.minutes+" "+t.min+
   "</span><br>"+esc(d.prompt)+"</div>").join("");
 $("checklist").innerHTML=p.checklist.map(c=>'<label><input type="checkbox"><span>'+esc(c)+"</span></label>").join("");}
async function create(showMsg){try{
 const r=await fetch("/api/create",{method:"POST",headers:{"Content-Type":"application/json"},
   body:JSON.stringify(input())});
 const data=await r.json(); if(!r.ok)throw new Error(data.error||r.status);
 plan=data; render(); if(showMsg)$("msg").textContent=I18N[lang].ok;
}catch(e){$("msg").textContent=I18N[lang].err+e.message;}}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 render();}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{
 lang=b.dataset.lang;localStorage.setItem("ara1334-lang",lang);apply();create(false);});
$("run").onclick=()=>create(true);
apply(); create(false);
</script></body></html>
"""
