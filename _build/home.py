import sys,os,html
sys.path.insert(0,'/home/user/wl-build')
R=sys.argv[1]
src=open('/home/user/wl-build/build.py').read()
ns={}
exec(compile(src.split("index=head(")[0],'b','exec'),ns)   # head, FOOT, HOT, DISC, ICO
head,FOOT,HOT,DISC,ICO=ns['head'],ns['FOOT'],ns['HOT'],ns['DISC'],ns['ICO']
C=[
 dict(n=1,name="Inteligencia Artificial para Todos",by="Ariel José Alegre",best="Mejor para aprender con clases en directo",fmt="8 módulos, clases en directo",lvl="Desde cero",price="117,37 €*",url=HOT,aff=True,guide="/guias/ia-para-todos/",
   why="Ruta cerrada de 8 módulos con docentes en directo: ideal si necesitas que alguien te guíe y poder preguntar.",
   pro=["Clases interactivas en directo con docentes","Pensado para personas sin conocimientos técnicos","Temario ordenado en 8 módulos"],
   con=["Las clases en directo exigen cuadrar horarios","Es de iniciación: se queda corto si ya usas IA a diario"]),
 dict(n=2,name="IA para Principiantes: De Cero a Experto",by="Autor no indicado en Hotmart",best="Mejor para ir a tu ritmo",fmt="Taller grabado por capítulos",lvl="Desde cero",price="Ver en Hotmart",url="https://hotmart.com/es/marketplace/productos/ia-para-principiantes-de-cero-a-experto/C104454465R",aff=False,
   why="Grabación de un taller en vivo, ordenada por capítulos. Acceso inmediato y 24/7 para avanzar cuando quieras.",
   pro=["Acceso inmediato, a tu ritmo","Se centra en ChatGPT y Gemini y en escribir buenos prompts","Puedes repetir cada capítulo"],
   con=["Sin clases en directo para resolver dudas","Es un taller grabado, no un programa largo"]),
 dict(n=3,name="IA para Todos: Aprende y Aplícalo Fácilmente",by="Victor Manuel Castro de la Cruz",best="Mejor para usar la IA en el día a día",fmt="3 semanas, con sesiones en vivo",lvl="Desde cero",price="Ver en Hotmart",url="https://hotmart.com/es/marketplace/productos/ia-para-todos-aprende-y-aplicalo-facilmente/E96039928Q",aff=False,
   why="Tres semanas para aprender chatbots, asistentes, generadores de contenido y automatización aplicados a tareas cotidianas.",
   pro=["Muy práctico: herramientas para la vida diaria y el trabajo","Sesiones en vivo para resolver dudas","Duración corta y concreta"],
   con=["Menos profundidad que un programa largo","Las sesiones en vivo tienen horario"]),
 dict(n=4,name="IA desde Cero: Aprende IA Sin Programar",by="SAPIENS360",best="Mejor para emprendedores y creadores",fmt="Curso práctico online",lvl="Desde cero",price="Ver en Hotmart",url="https://hotmart.com/es/marketplace/productos/ia-desde-cero-aprende-inteligencia-artificial-sin-programar/I101509180O",aff=False,
   why="Enfocado a dominar herramientas modernas rápido y sin relleno, pensando en quien quiere aplicarlas a su negocio o contenido.",
   pro=["Directo al grano, sin teoría innecesaria","Orientado a emprendedores y creadores de contenido"],
   con=["La página da poco detalle del temario: revísalo antes de comprar","Habla de generar ingresos: desconfía de cualquier promesa de resultados"]),
 dict(n=5,name="Haz tu Tesis con Inteligencia Artificial",by="Javier André Rubio Calle",best="Mejor para estudiantes con tesis o TFG",fmt="Curso completo online",lvl="Estudiantes",price="Ver en Hotmart",url="https://hotmart.com/es/marketplace/productos/tesis-con-inteligencia-artificial/P82580424R",aff=False,
   why="Aplica la IA a un proyecto de investigación: desde plantear el problema hasta el marco conceptual.",
   pro=["Muy específico: resuelve un problema concreto","Valoración 5,0 en Hotmart (con solo 1 reseña)"],
   con=["Solo útil si estás con una tesis o TFG","Muy pocas reseñas todavía"]),
]
def btn(c,label=None,cls="btn-c"):
  rel='sponsored noopener' if c['aff'] else 'noopener'
  return f'<a class="{cls}" href="{c["url"]}" rel="{rel}" target="_blank">{label or ("Pulsa aquí y accede al curso" if c["aff"] else "Ver el curso en Hotmart")}</a>'
e=html.escape
picks=''.join(f'''<div class="pick{' top' if c['n']==1 else ''}"><span class="badge">{e(c['best'])}</span><h3>{e(c['name'])}</h3><div class="by">{e(c['by'])} · {e(c['fmt'])}</div><p>{e(c['why'])}</p>{btn(c, cls='btn-c' if c['aff'] else 'btn-o')}</div>''' for c in C[:3])
rows=''.join(f'''<tr class="{'hl' if c['aff'] else ''}"><td class="n">{c['n']}</td><td><b>{e(c['name'])}</b><br><span class="muted">{e(c['by'])}</span></td><td>{e(c['best'].replace('Mejor para ',''))}</td><td>{e(c['fmt'])}</td><td style="white-space:nowrap">{e(c['price'])}</td><td>{btn(c,'Ver curso','btn-c' if c['aff'] else 'btn-o')}</td></tr>''' for c in C)
revs=''.join(f'''<article class="review" id="curso-{c['n']}"><div class="rhead"><span class="rank">{c['n']}</span><span class="badge" style="margin:0">{e(c['best'])}</span></div>
<h3 style="font-size:clamp(22px,2.6vw,28px)">{e(c['name'])}</h3>
<div class="meta"><span>{e(c['by'])}</span><span>{e(c['fmt'])}</span><span>{e(c['lvl'])}</span><span>{e(c['price'])}</span></div>
<p style="margin-top:12px">{e(c['why'])}</p>
<div class="grid2"><div class="pc pro"><h4>A favor</h4><ul>{''.join('<li>'+e(x)+'</li>' for x in c['pro'])}</ul></div><div class="pc con"><h4>En contra</h4><ul>{''.join('<li>'+e(x)+'</li>' for x in c['con'])}</ul></div></div>
<div class="ractions">{btn(c, cls='btn-c' if c['aff'] else 'btn-o')}{f'<a class="btn-o" href="{c["guide"]}">Leer el análisis completo</a>' if c.get('guide') else ''}</div>
</article>''' for c in C)
dec=[("No sé nada de IA y quiero que me guíen","Inteligencia Artificial para Todos",1),("Quiero empezar hoy y a mi ritmo","IA para Principiantes",2),("Quiero aplicarla ya a mis tareas diarias","IA para Todos: Aprende y Aplícalo",3),("Tengo un negocio o creo contenido","IA desde Cero (SAPIENS360)",4),("Estoy haciendo la tesis o el TFG","Haz tu Tesis con IA",5)]
decrows=''.join(f'<tr><td>{e(a)}</td><td><a href="#curso-{n}"><b>{e(b)}</b></a></td></tr>' for a,b,n in dec)
faq=[("¿Cuál es el mejor curso de IA en español para empezar?","Depende de cómo aprendes. Si quieres clases guiadas y poder preguntar, Inteligencia Artificial para Todos. Si prefieres ir a tu ritmo, IA para Principiantes. La tabla «¿Cuál es para ti?» te ayuda a decidir."),
 ("¿Necesito saber programar?","No. Todos los cursos de esta lista están pensados para personas sin conocimientos técnicos."),
 ("¿Puedo pedir el reembolso si no me gusta?","Los cursos de Hotmart tienen un periodo de garantía para pedir el reembolso. Revisa el plazo exacto en la página de cada curso antes de comprar."),
 ("¿Por qué no aparecen cursos gratis?","Esta comparativa se centra en cursos completos en Hotmart. Prepararemos una guía aparte de opciones gratuitas."),
 ("¿Cobráis por recomendar estos cursos?","Solo de algunos. El curso marcado con fondo verde en la tabla tiene enlace de afiliado: si compras, recibimos una comisión y tú pagas lo mismo. Los demás enlaces no nos dan comisión.")]
faqh=''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in faq)
import json
ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},ensure_ascii=False)
ld2=json.dumps({"@context":"https://schema.org","@type":"ItemList","name":"Mejores cursos de IA en español","itemListElement":[{"@type":"ListItem","position":c['n'],"name":c['name'],"url":c['url']} for c in C]},ensure_ascii=False)

page=head("Los 5 mejores cursos de IA en español (2026): comparativa honesta · WorthLens","Comparamos los mejores cursos de inteligencia artificial en español de Hotmart: para quién es cada uno, formato, precio y pros y contras. Actualizado en diciembre de 2026.",f'\n<script type="application/ld+json">{ld}</script>\n<script type="application/ld+json">{ld2}</script>')+f'''
<section class="hero" style="padding-bottom:110px"><div class="in" style="display:block">
<span class="kicker">Comparativa actualizada · diciembre de 2026</span>
<h1 style="max-width:16em">Los 5 mejores cursos de IA en español para empezar desde cero</h1>
<p class="lead">Hemos revisado los cursos de inteligencia artificial en español de Hotmart para que elijas el tuyo en 5 minutos: para quién es cada uno, cómo se imparte y qué falla.</p>
<div class="byline"><span>Por <b>Equipo WorthLens</b></span><span>Revisado el 6/12/2026</span><span>5 cursos comparados</span><span>Contiene enlaces de afiliado</span></div>
</div></section>

<section><div class="in">
<div class="picks">{picks}</div>
</div></section>

<section class="band" style="padding-top:40px"><div class="in">
<div class="disc">{DISC}<span><strong>Transparencia:</strong> algunos enlaces son de afiliado. Si compras a través de ellos, WorthLens recibe una comisión sin coste extra para ti. Solo el curso n.º 1 tiene ahora enlace de afiliado; el orden se basa en para quién es cada curso, no en la comisión.</span></div>
<nav class="toc" aria-label="Contenido"><a href="#tabla">Comparativa rápida</a><a href="#para-ti">¿Cuál es para ti?</a><a href="#analisis">Análisis</a><a href="#metodo">Cómo elegimos</a><a href="#faq">Preguntas</a></nav>
<h2 id="tabla" style="margin-top:20px">Comparativa rápida</h2>
<div class="tbl"><table class="cmp"><thead><tr><th>#</th><th>Curso</th><th>Mejor para</th><th>Formato</th><th>Precio</th><th></th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">* Precio visto desde España el 6/12/2026. Los precios pueden cambiar: confírmalo siempre en Hotmart.</p>
</div></section>

<section class="band mist" id="para-ti"><div class="in">
<h2>¿Cuál es para ti?</h2>
<p class="muted" style="margin-bottom:20px">Busca tu situación y salta al curso que mejor encaja.</p>
<div class="tbl" style="background:#fff"><table class="facts" style="margin:0"><tbody>{decrows}</tbody></table></div>
</div></section>

<section class="band" id="analisis"><div class="in prose" style="max-width:860px">
<h2>Análisis de cada curso</h2>
{revs}
</div></section>

<section class="band mist" id="metodo"><div class="in">
<h2>Cómo elegimos los cursos</h2>
<div class="grid3" style="margin-top:22px">
<div class="card step">{ICO['search']}<h3>Solo IA aplicada</h3><p>Cursos que enseñan a usar herramientas de IA concretas. Descartamos los que solo prometen dinero fácil.</p></div>
<div class="card step">{ICO['scale']}<h3>Para quién es y para quién no</h3><p>Cada curso tiene su «mejor para» y sus puntos en contra, también el que nos da comisión.</p></div>
<div class="card step">{ICO['shield']}<h3>Datos de la fuente</h3><p>Datos sacados de la página oficial de cada curso, con fecha. Sin reseñas ni testimonios inventados.</p></div>
</div>
</div></section>

<section class="band"><div class="in prose" id="faq">
<h2>Preguntas frecuentes</h2>
{faqh}
</div></section>

<section class="band dark final"><div class="in">
<h2 style="color:#fff">¿Todavía dudas? Empieza por el n.º 1</h2>
<p class="lead" style="margin:0 auto">Es el más completo para aprender desde cero con ayuda de docentes en directo.</p>
<a class="cta" href="{HOT}" rel="sponsored noopener" target="_blank">Pulsa aquí y accede al curso<small>Inteligencia Artificial para Todos · Hotmart</small></a>
</div></section>

<div class="sticky"><a class="cta" href="{HOT}" rel="sponsored noopener" target="_blank">Ver el curso n.º 1</a></div>
'''+FOOT
open(os.path.join(R,'index.html'),'w').write(page)
print('home ok')
