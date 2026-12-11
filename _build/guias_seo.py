"""Guías SEO por tema de vídeo (nicho pymes). Uso: python3 _build/guias_seo.py .
Aplica la ruta base solo a sus propias páginas (no hace falta volver a pasar base.py)."""
import sys, os, html, json, re
R = sys.argv[1]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py')).read()
ns = {}; exec(compile(src.split("index=head(")[0], 'b', 'exec'), ns)
head, FOOT, DISC = ns['head'], ns['FOOT'], ns['DISC']
BASE = json.load(open(os.path.join(R, 'data/site.json')))['base'].rstrip('/')
e = html.escape
CURSO = 'https://go.hotmart.com/N108729343C'

GUIAS = [
 dict(slug='cuanto-cobrar-autonomo',
  title='Cuánto cobrar como autónomo: cálculo paso a paso y el prompt de IA · WorthLens',
  desc='Calcula tu precio mínimo por hora y un precio justo con margen a partir de tus gastos, lo que quieres ganar y tus horas facturables. Con ejemplo y prompt para ChatGPT.',
  h1='Cuánto cobrar como autónomo (cálculo paso a paso + el prompt de IA)',
  lead='La mayoría de autónomos pone precio mirando a la competencia. El precio bueno sale de tus números: lo que gastas, lo que quieres ganar y las horas que de verdad puedes facturar.',
  prompt='Soy autónomo de [sector] en [ciudad]. Mis gastos fijos al mes son [X] € (cuota de autónomos incluida), quiero ganar [Y] € netos al mes y puedo facturar [Z] horas al mes. Calcula: 1) mi precio mínimo por hora, 2) un precio justo con un 20 % de margen, 3) el precio de mis 3 servicios principales [lista con horas de cada uno]. Explícalo en una tabla y dime qué subir primero.',
  pasos=[('Suma tus gastos fijos del mes','Cuota de autónomos, alquiler, gestoría, software, seguros, vehículo y teléfono.'),
         ('Decide cuánto quieres ganar','El neto que necesitas para vivir, más lo que apartas para impuestos.'),
         ('Cuenta tus horas facturables reales','No son 160: quita desplazamientos, presupuestos, papeleo y vacaciones. Lo normal es 80-110 al mes.'),
         ('Divide','(Gastos + lo que quieres ganar) ÷ horas facturables = tu precio mínimo por hora.'),
         ('Añade margen','Un 15-25 % por encima para imprevistos, impagos y meses flojos.')],
  ejemplo='Ejemplo orientativo: gastos fijos 900 €, quieres ganar 2.000 € y facturas 100 horas. Precio mínimo: (900 + 2.000) ÷ 100 = 29 € la hora. Con un 20 % de margen: unos 35 € la hora antes de IVA.',
  faq=[('¿Cuánto cobra un autónomo por hora en España?','Depende mucho del sector y la zona. Por eso conviene calcularlo con tus propios gastos y horas en lugar de copiar a otros.'),
       ('¿El precio por hora incluye el IVA?','No. El cálculo es sin IVA; el IVA se suma en la factura y no es ingreso tuyo.'),
       ('¿Cada cuánto debo revisar mis precios?','Al menos una vez al año o cuando suben tus gastos. Avisa a tus clientes con un mes de antelación.')]),
 dict(slug='presupuesto-con-chatgpt',
  title='Cómo hacer un presupuesto con ChatGPT en 1 minuto (prompt + ejemplo) · WorthLens',
  desc='Prompt para que ChatGPT, Claude o Gemini te escriban un presupuesto claro con partidas, IVA, plazos y condiciones de pago, y cómo revisarlo antes de enviarlo.',
  h1='Cómo hacer un presupuesto con ChatGPT en 1 minuto (prompt + ejemplo)',
  lead='Un presupuesto claro se acepta antes. La IA te lo redacta con partidas, IVA y condiciones en un minuto; tú solo pones los datos y lo revisas.',
  prompt='Eres mi asistente comercial. Redacta un presupuesto para [cliente] por [servicio]. Partidas: [lista con cantidad y precio]. Incluye: descripción de cada partida, subtotal, IVA del 21 % desglosado, total, plazo de entrega [plazo], forma de pago [50 % al aceptar y 50 % al terminar] y validez de 15 días. Termina con una frase corta que invite a confirmar. Tono cercano y profesional.',
  pasos=[('Prepara los datos','Cliente, servicio, partidas con cantidad y precio, plazo y forma de pago.'),
         ('Pega el prompt','En ChatGPT, Claude o Gemini, cambiando lo que va entre corchetes.'),
         ('Revisa las cuentas','La IA puede equivocarse al sumar: comprueba subtotal, IVA y total.'),
         ('Pásalo a tu plantilla','Copia el texto en tu programa de facturación o en un documento con tu logo.'),
         ('Haz seguimiento','Si en 3 días no contesta, pide a la IA un mensaje de seguimiento corto.')],
  ejemplo='Truco: si dictas el trabajo en una nota de voz y pegas la transcripción, la IA te saca las partidas sola. Solo te queda poner los precios.',
  faq=[('¿Es fiable que ChatGPT haga las cuentas?','Para redactar sí; las sumas revísalas siempre tú o pásalas a tu programa de facturación.'),
       ('¿Puedo poner datos de mis clientes?','Mejor no pegues DNI, teléfonos ni cuentas bancarias. Usa el nombre y añade el resto al final en tu plantilla.'),
       ('¿Sirve la versión gratis?','Sí, ChatGPT, Claude y Gemini gratis lo hacen bien.')]),
]

for g in GUIAS:
    faq = g['faq']
    schema = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}, ensure_ascii=False)
    pasos = ''.join(f'<li><b>{e(t)}.</b> {e(x)}</li>' for t, x in g['pasos'])
    faqh = ''.join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q, a in faq)
    page = head(g['title'], g['desc']) + f'''
<script type="application/ld+json">{schema}</script>
<section class="hero2"><div class="in" style="display:block"><span class="kicker">Guía para autónomos y pymes</span><h1 style="max-width:18em">{e(g['h1'])}</h1><p class="lead">{e(g['lead'])}</p></div></section>
<section class="band"><div class="in prose">
<h2>El prompt (cópialo)</h2>
<div class="prompt"><pre id="p0">{e(g['prompt'])}</pre><button class="copy" data-t="p0">Copiar prompt</button></div>
<h2>Paso a paso</h2><ol>{pasos}</ol>
<p class="note">{e(g['ejemplo'])}</p>
</div></section>
<section class="band mist"><div class="in">
<h2>Siguiente paso</h2>
<div class="grid2"><div class="pick top"><span class="badge">Gratis</span><h3>10 prompts para tu negocio</h3><div class="by">WorthLens</div><p>Presupuestos, reseñas, posts, cobros y más, listos para copiar.</p><a class="btn-c" href="/negocio/">Ver los 10 prompts</a></div>
<div class="pick"><span class="badge">Pack PDF · 7,90 €</span><h3>60 prompts de IA para autónomos y pymes</h3><div class="by">WorthLens</div><p>Vender, cobrar, clientes, redes, organización y Google en un solo PDF.</p><a class="btn-c" href="/pack/">Ver el pack</a></div></div>
<div class="disc">{DISC}<span><b>Aviso de afiliación:</b> si compras el curso a través de este enlace, WorthLens recibe una comisión y tú pagas lo mismo.</span></div>
<p class="note">¿Quieres montar el sistema completo? <a href="{CURSO}" rel="sponsored nofollow">Curso Automatiza Tu Negocio con IA</a>.</p>
</div></section>
<section class="band"><div class="in prose"><h2>Preguntas frecuentes</h2>{faqh}</div></section>
<script>{{for(const b of document.querySelectorAll('.copy')){{b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(document.getElementById(b.dataset.t).textContent);b.textContent='¡Copiado!';setTimeout(()=>b.textContent='Copiar prompt',1500)}}catch(err){{b.textContent='Selecciona y copia el texto'}}}})}}}}</script>
''' + FOOT
    page = re.sub(r'(href|src)="/(?!/)', lambda m: f'{m.group(1)}="{BASE}/', page)
    page = re.sub(r'href="(https://go\.hotmart\.com/[A-Z0-9]+)"', lambda m: f'href="{m.group(1)}?src=web-{g["slug"]}"', page)
    os.makedirs(os.path.join(R, g['slug']), exist_ok=True)
    open(os.path.join(R, g['slug'], 'index.html'), 'w').write(page)
    print(g['slug'], 'ok')
