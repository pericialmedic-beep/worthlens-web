import os,sys
R=sys.argv[1]
import json as _j
_HL=_j.load(open(os.path.join(R,'data/hotlinks.json')))
HOT=(_HL.get('O93863801R') or {}).get('hotlink') or "https://hotmart.com/es/marketplace/productos/ia-para-todos/O93863801R"
LOGO='<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="17" fill="#0a1628" stroke="#22c7a9" stroke-width="3"/><path d="M11 14l4 13 5-9 5 9 4-13" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def head(title,desc,extra=""):
  return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,{LOGO.replace('"',"'").replace('#','%23').replace(' aria-hidden=\'true\'',' xmlns=\'http://www.w3.org/2000/svg\'')}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Sora:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">{extra}
</head>
<body>
<header class="top"><div class="in"><a class="brand" href="/">{LOGO}WorthLens</a><nav class="nav"><a href="/#metodo">Cómo analizamos</a><a href="/afiliacion.html">Transparencia</a><a href="/#guias">Guías</a></nav></div></header>
'''
FOOT='''<footer class="foot"><div class="in"><div><a href="/aviso-legal.html">Aviso legal</a><a href="/privacidad.html">Privacidad</a><a href="/afiliacion.html">Afiliación</a></div><div>© 2026 WorthLens Media · IA práctica, vista con lupa</div></div></footer>
</body>
</html>
'''
DISC='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="#f3c14b"/><path d="M12 7v6M12 16.5v.5" stroke="#4a3d16" stroke-width="2.2" stroke-linecap="round"/></svg>'

LENS='''<svg viewBox="0 0 520 470" role="img" aria-label="Una lupa amplía la ficha de un curso de IA y muestra sus datos clave">
<defs>
<linearGradient id="cardg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b3556"/><stop offset="1" stop-color="#132a46"/></linearGradient>
<radialGradient id="glass" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffffff" stop-opacity=".22"/><stop offset=".6" stop-color="#ffffff" stop-opacity=".05"/><stop offset="1" stop-color="#22c7a9" stop-opacity=".12"/></radialGradient>
<clipPath id="lc"><circle cx="300" cy="215" r="122"/></clipPath>
<filter id="sh" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="24" stdDeviation="22" flood-color="#000" flood-opacity=".45"/></filter>
</defs>
<g filter="url(#sh)">
<rect x="40" y="60" width="330" height="360" rx="22" fill="url(#cardg)" stroke="#2a4a70"/>
<rect x="62" y="84" width="286" height="120" rx="14" fill="#22c7a9" opacity=".18"/>
<circle cx="110" cy="144" r="30" fill="#22c7a9" opacity=".55"/><path d="M98 144l9 9 17-19" stroke="#0a1628" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="156" y="120" width="160" height="14" rx="7" fill="#cfe3f3" opacity=".7"/><rect x="156" y="146" width="110" height="10" rx="5" fill="#cfe3f3" opacity=".35"/>
<rect x="62" y="226" width="200" height="14" rx="7" fill="#cfe3f3" opacity=".55"/>
<rect x="62" y="254" width="260" height="10" rx="5" fill="#cfe3f3" opacity=".25"/><rect x="62" y="274" width="240" height="10" rx="5" fill="#cfe3f3" opacity=".25"/><rect x="62" y="294" width="250" height="10" rx="5" fill="#cfe3f3" opacity=".25"/>
<rect x="62" y="340" width="150" height="48" rx="12" fill="#ff6b4a"/><rect x="84" y="359" width="106" height="10" rx="5" fill="#fff" opacity=".9"/>
</g>
<g clip-path="url(#lc)">
<rect x="170" y="85" width="260" height="260" fill="#f4f8fb"/>
<text x="214" y="165" font-family="Sora,sans-serif" font-weight="700" font-size="28" fill="#0a1628">8 módulos</text>
<text x="210" y="212" font-family="Sora,sans-serif" font-weight="700" font-size="28" fill="#119b83">En directo</text>
<text x="214" y="259" font-family="Sora,sans-serif" font-weight="700" font-size="28" fill="#0a1628">Desde cero</text>
<rect x="214" y="280" width="150" height="10" rx="5" fill="#0a1628" opacity=".15"/>
</g>
<circle cx="300" cy="215" r="122" fill="url(#glass)"/>
<circle cx="300" cy="215" r="122" fill="none" stroke="#22c7a9" stroke-width="16"/>
<circle cx="300" cy="215" r="131" fill="none" stroke="#0a1628" stroke-width="3" opacity=".6"/>
<path class="glint" d="M232 150a95 95 0 0 1 60-50" stroke="#fff" stroke-width="8" stroke-linecap="round" fill="none" opacity=".55"/>
<path d="M388 305l78 78" stroke="#0a1628" stroke-width="34" stroke-linecap="round"/>
<path d="M388 305l78 78" stroke="#22c7a9" stroke-width="22" stroke-linecap="round"/>
<path d="M404 321l56 56" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".35"/>
</svg>'''

ICO={
'search':'<svg viewBox="0 0 34 34" aria-hidden="true"><circle cx="14" cy="14" r="10" fill="none" stroke="#22c7a9" stroke-width="3.5"/><path d="M22 22l8 8" stroke="#0a1628" stroke-width="4" stroke-linecap="round"/></svg>',
'scale':'<svg viewBox="0 0 34 34" aria-hidden="true"><path d="M17 4v26M7 30h20M5 12h24" stroke="#0a1628" stroke-width="3" stroke-linecap="round"/><path d="M5 12l-4 9h8zM29 12l-4 9h8z" fill="#22c7a9"/></svg>',
'shield':'<svg viewBox="0 0 34 34" aria-hidden="true"><path d="M17 3l12 5v8c0 8-5 13-12 15C10 29 5 24 5 16V8z" fill="#22c7a9"/><path d="M11 17l4 4 8-9" stroke="#0a1628" stroke-width="3.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}

index=head("WorthLens Media · Cursos de IA analizados con lupa","Guías honestas de cursos de inteligencia artificial en español: qué enseñan, para quién son y qué no te cuentan antes de pagar.")+f'''
<section class="hero"><div class="in">
<div>
<span class="kicker">Cursos de IA en español, analizados a fondo</span>
<h1>Antes de pagar un curso de IA, <em>míralo con lupa</em></h1>
<p class="lead">Leemos el temario, comprobamos el precio desde España y te contamos para quién es cada curso y para quién no.</p>
<div class="btns"><a class="btn btn-teal" href="#guias">Ver las guías</a><a class="btn btn-ghost" href="#metodo">Cómo analizamos</a></div>
</div>
<div class="lens">{LENS}</div>
</div></section>

<section class="band" id="guias"><div class="in">
<h2>Guía destacada</h2>
<p class="muted" style="margin-bottom:26px">Empezamos por el curso más pedido para dar los primeros pasos con la IA.</p>
<a class="feature" href="/guias/ia-para-todos/">
<div class="art"><svg viewBox="0 0 320 220" style="width:100%;max-width:340px" role="img" aria-label="Portada del curso Inteligencia Artificial para Todos"><rect x="10" y="10" width="300" height="200" rx="20" fill="#22c7a9"/><circle cx="262" cy="52" r="70" fill="#0a1628" opacity=".12"/><circle cx="276" cy="182" r="22" fill="#fff" opacity=".25"/><text x="32" y="78" font-family="Sora,sans-serif" font-weight="700" font-size="22" fill="#0a1628">Inteligencia</text><text x="32" y="108" font-family="Sora,sans-serif" font-weight="700" font-size="22" fill="#0a1628">Artificial</text><text x="32" y="138" font-family="Sora,sans-serif" font-weight="700" font-size="22" fill="#fff">para Todos</text><rect x="32" y="160" width="128" height="30" rx="15" fill="#0a1628"/><text x="96" y="180" text-anchor="middle" font-family="DM Sans,sans-serif" font-weight="700" font-size="13" fill="#fff">8 módulos</text></svg></div>
<div class="txt">
<h3>Inteligencia Artificial para Todos: ¿merece la pena?</h3>
<p>El curso de Ariel José Alegre en Hotmart promete enseñar IA a cualquiera, sin conocimientos técnicos. Lo desmontamos pieza a pieza: temario, formato, precio y lo que debes comprobar antes de apuntarte.</p>
<div class="tags"><span class="tag">Principiante</span><span class="tag">8 módulos</span><span class="tag">Clases en directo</span><span class="tag">Español</span></div>
<span class="more">Leer el análisis →</span>
</div>
</a>
</div></section>

<section class="band mist" id="metodo"><div class="in">
<h2>Cómo analizamos cada curso</h2>
<p class="muted" style="margin-bottom:28px;max-width:40em">Tres reglas que aplicamos siempre, también cuando el curso nos da comisión.</p>
<div class="grid3">
<div class="card step">{ICO['search']}<h3>Solo IA aplicada</h3><p>Cursos que enseñan a usar herramientas concretas de IA. Nada de promesas de dinero fácil.</p></div>
<div class="card step">{ICO['scale']}<h3>Lo bueno y lo malo</h3><p>Cada guía dice para quién es el curso y, sobre todo, para quién no lo es.</p></div>
<div class="card step">{ICO['shield']}<h3>Datos comprobables</h3><p>Precio visto desde España, con fecha, y datos sacados de la página oficial. Sin testimonios inventados.</p></div>
</div>
</div></section>

<section class="band dark"><div class="in" style="text-align:center">
<h2 style="color:#fff">Transparencia ante todo</h2>
<p class="lead" style="margin:0 auto 22px">Algunos enlaces son de afiliado: si compras, WorthLens recibe una comisión y tú pagas lo mismo. Así mantenemos las guías gratis.</p>
<a class="btn btn-ghost" href="/afiliacion.html">Cómo funciona la afiliación</a>
</div></section>
'''+FOOT

guide=head("Inteligencia Artificial para Todos: opinión y análisis del curso · WorthLens","Análisis honesto del curso Inteligencia Artificial para Todos de Hotmart: para quién es, qué incluye, precio en España y qué comprobar antes de comprarlo.")+f'''
<section class="hero"><div class="in">
<div>
<span class="kicker">Análisis · revisado el 6 de diciembre de 2026</span>
<h1>Inteligencia Artificial para Todos: <em>¿merece la pena?</em></h1>
<p class="lead">Analizamos el curso de Ariel José Alegre en Hotmart, pensado para empezar con la IA desde cero y sin conocimientos técnicos.</p>
</div>
<aside class="verdict">
<h3>En pocas palabras</h3>
<p class="big">Una buena puerta de entrada a la IA si quieres clases guiadas y en directo.</p>
<div class="price"><b>117,37&nbsp;€</b><span class="muted">precio visto desde España el 6/12/2026</span></div>
<a class="cta" href="{HOT}" rel="sponsored noopener" target="_blank">Pulsa aquí y accede al curso<small>Ver temario y precio actual en Hotmart</small></a>
</aside>
</div></section>

<div class="in"><nav class="toc" aria-label="Contenido"><a href="#resumen">Resumen</a><a href="#para-quien">Para quién es</a><a href="#pros">Lo bueno</a><a href="#comprobar">Antes de comprar</a><a href="#faq">Preguntas</a></nav></div>

<section class="band" style="padding-top:28px"><div class="in">
<div class="disc">{DISC}<span><strong>Aviso de afiliación:</strong> esta guía contiene enlaces de afiliado. Si compras el curso a través de ellos, WorthLens recibe una comisión sin coste extra para ti. Nuestra opinión no depende de ello.</span></div>
<div class="grid2" id="resumen">
<div class="card"><h2 style="font-size:26px">Ficha del curso</h2>
<table class="facts">
<tr><td>Curso</td><td>Inteligencia Artificial para Todos</td></tr>
<tr><td>Autor</td><td>Ariel José Alegre</td></tr>
<tr><td>Idioma</td><td>Español</td></tr>
<tr><td>Nivel</td><td>Principiante, sin conocimientos técnicos</td></tr>
<tr><td>Formato</td><td>8 módulos con clases interactivas en directo</td></tr>
<tr><td>Plataforma</td><td>Hotmart</td></tr>
</table></div>
<div class="card" id="para-quien"><h2 style="font-size:26px">¿Es para ti?</h2>
<h3 style="margin-top:8px">Sí, si…</h3>
<ul class="list yes"><li>Oyes hablar de ChatGPT a diario y no sabes por dónde empezar.</li><li>Quieres usar la IA en tu trabajo sin aprender a programar.</li><li>Prefieres una ruta ordenada a vídeos sueltos.</li></ul>
<h3 style="margin-top:18px">No, si…</h3>
<ul class="list no"><li>Ya usas la IA a diario con soltura.</li><li>Buscas programar modelos o ciencia de datos.</li><li>No puedes seguir clases con horario fijo.</li></ul>
</div>
</div>
</div></section>

<section class="band mist"><div class="in grid2">
<div id="pros"><h2>Lo que nos gusta</h2>
<ul class="list yes"><li>Enfoque práctico y accesible, sin tecnicismos.</li><li>Estructura cerrada en 8 módulos: sabes qué aprenderás y en qué orden.</li><li>Clases en directo con docentes, poco habitual a este precio.</li></ul></div>
<div id="comprobar"><h2>Comprueba antes de comprar</h2>
<ul class="list chk"><li>El calendario de las clases en directo y si quedan grabadas.</li><li>El plazo de garantía de reembolso que indica Hotmart.</li><li>Si incluye certificado, por si lo necesitas.</li></ul></div>
</div></section>

<section class="band"><div class="in prose" id="faq">
<h2>Preguntas frecuentes</h2>
<details><summary>¿Necesito saber programar?</summary><p>No. El curso está pensado para personas sin conocimientos técnicos previos.</p></details>
<details><summary>¿Dónde se compra y cómo se paga?</summary><p>En Hotmart, la plataforma donde está alojado el curso. El pago y el acceso los gestiona Hotmart.</p></details>
<details><summary>¿Y si no me convence?</summary><p>Los productos de Hotmart tienen un periodo de garantía para pedir el reembolso. Consulta el plazo exacto en la página del curso antes de comprar.</p></details>
<details><summary>¿WorthLens es el creador del curso?</summary><p>No. WorthLens lo analiza y lo recomienda como afiliado. El curso es de su autor y se vende en Hotmart.</p></details>
</div></section>

<section class="band dark final"><div class="in">
<h2 style="color:#fff">¿Listo para empezar con la IA?</h2>
<p class="lead" style="margin:0 auto">Revisa el temario completo y el precio actual en la página oficial.</p>
<a class="cta" href="{HOT}" rel="sponsored noopener" target="_blank">Pulsa aquí y accede al curso<small>Pago seguro en Hotmart</small></a>
<p class="muted" style="color:#8fa3b8">Datos sacados de la página pública del curso en Hotmart.</p>
</div></section>

<div class="sticky"><a class="cta" href="{HOT}" rel="sponsored noopener" target="_blank">Pulsa aquí y accede al curso</a></div>
'''+FOOT

def legal(fn,title,body):
  open(os.path.join(R,fn),'w').write(head(title+" · WorthLens Media",title+" de WorthLens Media.")+f'<section class="band"><div class="in legal">{body}</div></section>\n'+FOOT)

os.makedirs(os.path.join(R,'guias/ia-para-todos'),exist_ok=True)
open(os.path.join(R,'index.html'),'w').write(index)
open(os.path.join(R,'guias/ia-para-todos/index.html'),'w').write(guide)
legal('afiliacion.html','Política de afiliación','<h1>Política de afiliación</h1><p>WorthLens Media participa en programas de afiliación, principalmente el de Hotmart. Cuando compras un producto a través de un enlace de esta web, podemos recibir una comisión. El precio para ti es el mismo.</p><p>Solo recomendamos cursos que enseñan aplicaciones concretas de inteligencia artificial y explicamos tanto lo bueno como lo que conviene revisar. No publicamos resultados ni ingresos garantizados.</p><p>Los enlaces de afiliado están marcados y cada guía incluye un aviso al principio.</p>')
legal('privacidad.html','Política de privacidad','<h1>Política de privacidad</h1><p>Esta web no tiene formularios, no pide datos personales y no instala cookies propias de análisis ni de publicidad.</p><p>Las fuentes tipográficas se cargan desde Google Fonts, que puede recibir la dirección IP del visitante.</p><p>Al pulsar un enlace hacia Hotmart sales de esta web. Desde ese momento se aplica la política de privacidad y de cookies de Hotmart, que gestiona la compra.</p><p>La web está alojada en GitHub Pages (GitHub, Inc.), que puede registrar datos técnicos de acceso, como la dirección IP, por seguridad.</p><p>Consultas: worthlens.media@gmail.com</p>')
legal('aviso-legal.html','Aviso legal','<h1>Aviso legal</h1><p>En cumplimiento de la Ley 34/2002, de servicios de la sociedad de la información (LSSI-CE), se informa:</p><table class="facts"><tr><td>Titular</td><td>[PENDIENTE: nombre y apellidos o razón social]</td></tr><tr><td>NIF</td><td>[PENDIENTE]</td></tr><tr><td>Domicilio</td><td>[PENDIENTE]</td></tr><tr><td>Correo electrónico</td><td>worthlens.media@gmail.com</td></tr><tr><td>Sitio web</td><td>worthlensmedia.com</td></tr></table><p>Los contenidos de esta web son informativos. Las opiniones sobre cursos no sustituyen a la información oficial de cada producto, que prevalece en caso de discrepancia.</p><p>Las marcas y nombres de cursos citados pertenecen a sus respectivos titulares.</p>')
legal('404.html','Página no encontrada','<h1>Esta página no existe</h1><p><a href="/">Volver al inicio</a></p>')
print("ok")
