import sys,os,html,json
R=sys.argv[1]
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'build.py')).read()
ns={};exec(compile(src.split("index=head(")[0],'b','exec'),ns)
head,FOOT,HOT,DISC,ICO=ns['head'],ns['FOOT'],ns['HOT'],ns['DISC'],ns['ICO']
e=html.escape
HM="https://hotmart.com/es/marketplace/productos/"
CATS=[
 dict(id="empezar",ico="1",col="#e3f8f3",name="IA para empezar desde cero",desc="Si nunca has usado la IA o solo has probado ChatGPT.",items=[
  dict(name="Inteligencia Artificial para Todos",by="Ariel José Alegre",best="Aprender con clases en directo",fmt="8 módulos en directo",rt="—",url=HOT,aff=True,guide="/guias/ia-para-todos/"),
  dict(name="IA para Principiantes: De Cero a Experto",by="Autor no indicado",best="Ir a tu ritmo",fmt="Taller grabado",rt="—",url=HM+"ia-para-principiantes-de-cero-a-experto/C104454465R"),
  dict(name="IA para Todos: Aprende y Aplícalo Fácilmente",by="Victor M. Castro de la Cruz",best="Usarla en el día a día",fmt="3 semanas, sesiones en vivo",rt="—",url=HM+"ia-para-todos-aprende-y-aplicalo-facilmente/E96039928Q"),
 ]),
 dict(id="docentes",ico="2",col="#eef2ff",name="IA para docentes",desc="Para profesores y formadores que quieren preparar clases en menos tiempo.",items=[
  dict(name="IA y TICs para la Innovación Educativa",by="Soluciones Educativas T&C",best="La formación docente más valorada",fmt="Formación integral, ediciones dos veces al mes",rt="★ 4,9 <small>(260)</small>",url=HM+"inteligencia-artificial-aplicada-a-la-educacion/N90262089Y"),
  dict(name="Inteligencia Artificial en el Aula",by="Corporación Magisterio",best="Introducción rápida para el aula",fmt="Curso online",rt="★ 4,8 <small>(10)</small>",url=HM+"inteligencia-artificial-en-el-aula/A88594519W"),
  dict(name="Aprende a Planificar con IA",by="Autor no indicado",best="Planificar clases con ChatGPT",fmt="4 clases + clase de regalo",rt="—",url=HM+"aprende-a-planificar-con-inteligencia-artificial/H87641815R"),
 ]),
 dict(id="vender",ico="3",col="#fff3ef",name="IA para tu negocio y para vender",desc="Para emprendedores, comercios y profesionales del marketing.",items=[
  dict(name="Automatiza Tu Negocio con Inteligencia Artificial",by="Ariel José Alegre",best="Automatizar tareas de empresa",fmt="Curso online con casos por sector",rt="★ 5,0 <small>(1)</small>",url=HM+"automatiza-tu-negocio-con-inteligencia-artificial/Y88610966F"),
  dict(name="Curso Aiwhiz: IA para tu negocio",by="Aiwhiz",best="Aprender en ratos libres",fmt="Lecciones de menos de 5 min con plantilla",rt="—",url="https://go.hotmart.com/X108684375H",aff=True),
  dict(name="Dispara tus ventas con Inteligencia Artificial",by="Jurgen Klaric",best="Vender más con IA",fmt="Tutoriales, ejercicios y plantillas",rt="★ 4,4 <small>(17)</small>",url=HM+"dispara-tus-ventas-con-inteligencia-artificial/Q80598755T"),
  dict(name="ADSPRO Premium: Tráfico de pago + IA",by="Rafael dos Santos Costa",best="Anuncios profesionales con IA",fmt="400+ clases, 80 h, clases en vivo",rt="Bien valorado",url=HM+"adspromentoring/I38906638E"),
 ]),
]
HL=json.load(open(os.path.join(R,'data/hotlinks.json')))
for _c in CATS:
  for _i in _c['items']:
    _k=_i['url'].rstrip('/').split('/')[-1]
    _h=(HL.get(_k) or {}).get('hotlink')
    if _h: _i['url']=_h; _i['aff']=True
def btn(c,label=None,cls=None):
  aff=c.get('aff');rel='sponsored noopener' if aff else 'noopener'
  cls=cls or ('btn-c' if aff else 'btn-o')
  return f'<a class="{cls}" href="{c["url"]}" rel="{rel}" target="_blank">{label or ("Pulsa aquí y accede al curso" if aff else "Ver en Hotmart")}</a>'
def table(cat):
  rows=''.join(f'''<tr class="{'hl' if c.get('aff') else ''}"><td class="n">{i+1}</td><td><b>{e(c['name'])}</b><br><span class="muted">{e(c['by'])}</span></td><td>{e(c['best'])}</td><td>{e(c['fmt'])}</td><td class="rt">{c['rt']}</td><td>{btn(c,'Ver curso')}{f'<div style="margin-top:6px;text-align:center"><a href="{c["guide"]}" style="font-size:13px">Leer análisis</a></div>' if c.get('guide') else ''}</td></tr>''' for i,c in enumerate(cat['items']))
  return f'<div class="tbl"><table class="cmp"><thead><tr><th>#</th><th>Curso</th><th>Mejor para</th><th>Formato</th><th>Valoración en Hotmart</th><th></th></tr></thead><tbody>{rows}</tbody></table></div>'
cats=''.join(f'<a class="cat" href="#{c["id"]}"><div class="ico" style="background:{c["col"]}">{c["ico"]}</div><h3>{e(c["name"])}</h3><p>{e(c["desc"])}</p><span class="go">{len(c["items"])} cursos comparados</span></a>' for c in CATS)
sections=''.join(f'''<section class="band{' mist' if i%2==0 else ''}" id="{c['id']}"><div class="in">
<div class="secthead"><div><h2 style="margin:0">{e(c['name'])}</h2><p class="muted" style="margin:6px 0 0">{e(c['desc'])}</p></div></div>
{table(c)}
</div></section>''' for i,c in enumerate(CATS))
TI=lambda d:f'<svg viewBox="0 0 26 26" aria-hidden="true"><circle cx="13" cy="13" r="12" fill="#e3f8f3"/><path d="{d}" stroke="#119b83" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
trust=''.join(f'<div>{TI(d)}{t}</div>' for d,t in [("M8 13l3.5 3.5L18 10","Datos sacados de Hotmart, con fecha"),("M9 9h8M9 13h8M9 17h5","Precio visto desde España"),("M13 7v7M13 18v.5","Aviso de afiliación siempre visible"),("M8 8l10 10M18 8L8 18","Nada de cursos de «dinero fácil»")])
faq=[("¿Cómo sé qué curso de IA me conviene?","Empieza por tu situación: si partes de cero, mira «IA para empezar»; si das clase, «IA para docentes»; si tienes un negocio, «IA para vender». En cada tabla, la columna «Mejor para» te dice para quién es cada curso."),
 ("¿De dónde salen las valoraciones?","Son las valoraciones públicas de cada curso en Hotmart, con el número de reseñas entre paréntesis, consultadas el 6 de diciembre de 2026. Si un curso no tiene, ponemos un guion."),
 ("¿Necesito saber programar?","No. Todos los cursos de esta web se pueden seguir sin conocimientos técnicos."),
 ("¿Puedo pedir el reembolso?","Los cursos de Hotmart tienen un periodo de garantía para pedir el reembolso. Revisa el plazo exacto en la página de cada curso."),
 ("¿Cobráis comisión?","De algunos cursos sí: están marcados en verde. Si compras a través de ese enlace, recibimos una comisión y tú pagas lo mismo.")]
faqh=''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in faq)
ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},ensure_ascii=False)
page=head("WorthLens · Encuentra el curso de IA adecuado para ti","Comparamos los cursos de inteligencia artificial en español con más valoraciones en Hotmart: para empezar, para docentes y para vender. Datos reales y aviso de afiliación claro.",f'\n<script type="application/ld+json">{ld}</script>')+f'''
<section class="hero2"><div class="in">
<div>
<span class="kicker">Comparamos cursos de IA en español con datos reales</span>
<h1>Elige tu curso de IA sin tirar el dinero</h1>
<p class="lead">Hemos revisado los cursos de inteligencia artificial con mejores valoraciones en Hotmart y los hemos ordenado por lo que necesitas: empezar desde cero, dar clase o vender más.</p>
<div class="btns"><a class="btn btn-teal" href="#categorias">Encuentra tu curso</a><a class="btn btn-ghost" href="/chuleta-prompts/">Chuleta gratis de prompts</a></div>
<div class="byline"><span>Por <b>Equipo WorthLens</b></span><span>Actualizado el 6/12/2026</span><span>10 cursos comparados</span><span>Contiene enlaces de afiliado</span></div>
</div>
<aside class="toppick">
<div class="lbl">El más valorado de nuestra selección</div>
<h3>IA y TICs para la Innovación Educativa</h3>
<div><span class="stars">★★★★★</span> <b>4,9</b> <span class="muted">· 260 reseñas en Hotmart</span></div>
<ul><li>Para docentes de primaria, secundaria y universidad</li><li>ChatGPT, Claude y Copilot aplicados al aula</li><li>Nuevas ediciones dos veces al mes</li></ul>
<a class="btn-o" href="{HM}inteligencia-artificial-aplicada-a-la-educacion/N90262089Y" rel="noopener" target="_blank">Ver el curso en Hotmart</a>
</aside>
</div></section>
<section class="trust"><div class="in">{trust}</div></section>

<section class="band" id="categorias"><div class="in">
<h2>¿Qué quieres conseguir con la IA?</h2>
<p class="muted" style="margin-bottom:24px">Elige tu caso y te enseñamos los cursos que mejor encajan, comparados lado a lado.</p>
<div class="cats">{cats}</div>
<div class="disc" style="margin-top:28px">{DISC}<span><strong>Transparencia:</strong> algunos enlaces son de afiliado y están marcados en verde. Si compras a través de ellos, WorthLens recibe una comisión sin coste extra para ti. El orden se basa en para quién es cada curso y en sus valoraciones, no en la comisión.</span></div>
</div></section>

{sections}

<section class="band"><div class="in">
<div class="gift">
<div><h2>Regalo: 15 prompts para empezar con la IA hoy</h2><p>Antes de pagar un curso, prueba. Una chuleta con prompts listos para copiar en ChatGPT, Claude o Gemini, para el trabajo, los estudios y el día a día.</p><a class="btn" href="/chuleta-prompts/">Abrir la chuleta gratis</a></div>
<div class="sheet"><b>Ejemplo de la chuleta</b><code>Actúa como mi asistente. Resume este texto en 5 puntos claros para alguien sin conocimientos técnicos: [pega el texto]</code><code>Escribe un correo amable para pedir un presupuesto a [empresa] sobre [servicio]. Máximo 120 palabras.</code></div>
</div>
</div></section>

<section class="band mist" id="metodo"><div class="in">
<h2>Por qué puedes fiarte de WorthLens</h2>
<div class="grid3" style="margin-top:22px">
<div class="card step">{ICO['search']}<h3>Solo IA que se aplica</h3><p>Cursos que enseñan herramientas concretas. Descartamos los que solo prometen hacerte rico.</p></div>
<div class="card step">{ICO['scale']}<h3>Datos, no opiniones vacías</h3><p>Valoraciones públicas, precio visto desde España y fecha de revisión en cada comparativa.</p></div>
<div class="card step">{ICO['shield']}<h3>Afiliación a la vista</h3><p>Marcamos los enlaces que nos dan comisión. No inventamos testimonios ni resultados.</p></div>
</div>
</div></section>

<section class="band"><div class="in prose" id="faq"><h2>Preguntas frecuentes</h2>{faqh}</div></section>

<section class="band dark final"><div class="in">
<h2 style="color:#fff">¿Empiezas desde cero?</h2>
<p class="lead" style="margin:0 auto">Nuestra recomendación para aprender con clases en directo y docentes que te guían.</p>
<a class="cta" href="{HOT}" rel="sponsored noopener" target="_blank">Pulsa aquí y accede al curso<small>Inteligencia Artificial para Todos · Hotmart</small></a>
</div></section>
<div class="sticky"><a class="cta" href="#categorias">Encuentra tu curso de IA</a></div>
'''+FOOT
open(os.path.join(R,'index.html'),'w').write(page)

P=[("Resumir cualquier texto","Actúa como mi asistente. Resume este texto en 5 puntos claros para alguien sin conocimientos técnicos:\n[pega el texto]"),
("Escribir un correo","Escribe un correo amable y profesional para [persona o empresa] sobre [tema]. Tono cercano, máximo 120 palabras, con un asunto claro."),
("Explicar algo difícil","Explícame [concepto] como si tuviera 12 años, con un ejemplo de la vida diaria y sin tecnicismos."),
("Planificar la semana","Tengo estas tareas: [lista]. Organízalas en un plan de lunes a viernes, poniendo primero lo urgente e importante, con bloques de 90 minutos."),
("Preparar una reunión","Voy a una reunión sobre [tema] con [quién]. Dame 5 preguntas clave que debería hacer y 3 riesgos que debería anticipar."),
("Responder a un cliente molesto","Un cliente se queja de esto: [mensaje]. Escribe una respuesta empática que reconozca el problema, ofrezca una solución y no suene a plantilla."),
("Ideas para redes sociales","Dame 10 ideas de publicaciones para [red social] de un negocio de [sector] en España. Para cada una: gancho de la primera frase y formato (vídeo, carrusel o foto)."),
("Mejorar un texto","Mejora este texto para que sea más claro y persuasivo, sin cambiar lo que dice. Después explícame en 3 puntos qué has cambiado:\n[pega el texto]"),
("Crear una tabla","Convierte esta información en una tabla con columnas [A], [B] y [C]:\n[pega la información]"),
("Aprender algo nuevo","Quiero aprender [tema] en 30 días dedicando 20 minutos al día. Diséñame un plan día a día con un ejercicio práctico cada semana."),
("Preparar una clase","Prepara una clase de 45 minutos sobre [tema] para alumnos de [curso o edad]: objetivo, actividad inicial, explicación, actividad práctica y evaluación rápida."),
("Revisar un contrato o documento","Lee este documento y dime en lenguaje sencillo qué me obliga a hacer, qué plazos tiene y qué puntos debería preguntar antes de firmar:\n[pega el texto]\n(Esto no sustituye a un abogado.)"),
("Comparar opciones","Compara [opción A] y [opción B] para [mi objetivo]. Dame una tabla con ventajas, desventajas y precio aproximado, y termina con tu recomendación razonada."),
("Hacer preguntas a un PDF","Te paso un documento. Antes de responder, hazme 3 preguntas para entender qué necesito saber de él."),
("Pedir mejores respuestas","Antes de responder, hazme las preguntas que necesites para darme la mejor respuesta posible sobre: [tu petición]")]
cards=''.join(f'<div class="prompt"><h3>{i+1}. {e(t)}</h3><pre id="p{i}">{e(p)}</pre><button class="copy" data-t="p{i}">Copiar prompt</button></div>' for i,(t,p) in enumerate(P))
os.makedirs(os.path.join(R,'chuleta-prompts'),exist_ok=True)
open(os.path.join(R,'chuleta-prompts/index.html'),'w').write(head("Chuleta gratis: 15 prompts de IA para empezar hoy · WorthLens","15 prompts listos para copiar en ChatGPT, Claude o Gemini: resumir, escribir correos, planificar, preparar clases y más. Gratis y en español.")+f'''
<section class="hero2"><div class="in" style="display:block"><span class="kicker">Gratis · sin registro</span><h1 style="max-width:15em">15 prompts de IA para empezar hoy</h1><p class="lead">Cópialos en ChatGPT, Claude o Gemini y cambia lo que va entre corchetes por tu caso.</p></div></section>
<section class="band"><div class="in prose">{cards}
<div class="gift" style="margin-top:36px"><div><h2>¿Quieres ir más allá de los prompts?</h2><p>Un curso te enseña a usar la IA con método. Compara los mejores según lo que necesitas.</p><a class="btn" href="/#categorias">Ver la comparativa de cursos</a></div></div>
</div></section>
<script>{{for(const b of document.querySelectorAll('.copy')){{b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(document.getElementById(b.dataset.t).textContent);b.textContent='¡Copiado!';setTimeout(()=>b.textContent='Copiar prompt',1500)}}catch(err){{b.textContent='Selecciona y copia el texto'}}}})}}}}</script>
'''+FOOT)
print('v4 ok')
