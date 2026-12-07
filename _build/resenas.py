"""Guía SEO: cómo responder a una reseña negativa en Google (nicho pymes, palabra NEGOCIO): /resenas/
Uso: python3 _build/resenas.py .   (antes de _build/base.py)"""
import sys, os, html, json
R = sys.argv[1]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py')).read()
ns = {}; exec(compile(src.split("index=head(")[0], 'b', 'exec'), ns)
head, FOOT, DISC = ns['head'], ns['FOOT'], ns['DISC']
e = html.escape
HL = json.load(open(os.path.join(R, 'data/hotlinks.json')))
curso = (HL.get('Y88610966F') or {}).get('hotlink') or 'https://go.hotmart.com/N108729343C'

PROMPT = "Eres el responsable de atención al cliente de mi negocio de [tipo de negocio]. Responde a esta reseña de Google: «[pega la reseña]». Agradece la opinión, reconoce el problema concreto sin excusas, pide disculpas, ofrece una solución o un contacto directo ([teléfono o correo]) y termina con una invitación a volver. Tono cercano y profesional, máximo 80 palabras, sin sonar a plantilla."
EJ = [
 ("Restaurante: «Tardaron muchísimo en servirnos»",
  "Hola, Laura. Gracias por contarnos tu experiencia y perdona la espera: el sábado tuvimos la sala llena y no estuvimos a la altura. Ya hemos reforzado el turno de fin de semana. Nos encantaría invitarte a un postre en tu próxima visita; pregunta por Marta. ¡Esperamos verte pronto!"),
 ("Peluquería: «No me hicieron el corte que pedí»",
  "Hola, Javier. Sentimos mucho que el resultado no fuera el que querías. Te ofrecemos un retoque gratuito cuando te venga bien: llámanos al [teléfono] y te damos cita con la misma estilista o con otra si lo prefieres. Gracias por decírnoslo, nos ayuda a mejorar."),
 ("Tienda online: «El pedido llegó roto»",
  "Hola, Ana. ¡Qué rabia recibir el pedido así! Lo sentimos de verdad. Escríbenos a [correo] con el número de pedido y una foto, y te enviamos uno nuevo sin coste o te devolvemos el importe, lo que prefieras. Ya estamos revisando el embalaje con la empresa de transporte."),
 ("Taller: «Me cobraron más de lo presupuestado»",
  "Hola, Pedro. Gracias por tu reseña. Entendemos tu enfado: cualquier cambio sobre el presupuesto debe avisarse antes, y en tu caso no lo hicimos bien. Llámanos al [teléfono] y revisamos la factura contigo línea por línea. Queremos que te vayas con la confianza que mereces."),
 ("Clínica o consulta: «Me hicieron esperar 40 minutos»",
  "Hola, Carmen. Disculpa la espera: ese día se alargaron varias consultas y no te avisamos, y eso debemos mejorarlo. A partir de ahora enviamos un mensaje si hay retraso de más de 15 minutos. Gracias por ayudarnos a cuidar mejor a nuestros pacientes."),
]
REGLAS = [
 ("Responde en 24-48 horas", "Quien lee las reseñas mira si el negocio contesta. Una respuesta rápida dice más que la propia queja."),
 ("Usa su nombre y el problema concreto", "Nada de «lamentamos las molestias». Nombra lo que pasó: así se nota que lo has leído."),
 ("Disculpa sin excusas", "Explicar está bien en una frase; justificarse en cinco suena a pelea."),
 ("Ofrece una solución y un contacto", "Teléfono, correo o una invitación. Saca la conversación de Google."),
 ("Escribe para los próximos clientes", "La respuesta la leerán cientos de personas que aún no te conocen. Escríbela para ellas."),
]
ej = ''.join(f'<div class="prompt"><h3>{e(t)}</h3><pre>{e(r)}</pre></div>' for t, r in EJ)
reglas = ''.join(f'<li><b>{e(t)}.</b> {e(x)}</li>' for t, x in REGLAS)
faq = [
 ("¿Puedo borrar una reseña negativa de Google?", "No. Solo puedes denunciarla si incumple las políticas de Google (insultos, spam, conflicto de intereses). Lo que sí está en tu mano es responder bien."),
 ("¿Es mejor no contestar?", "No. Una reseña negativa sin respuesta transmite que al negocio no le importa. Una buena respuesta puede convertirla en una prueba de buen servicio."),
 ("¿Se nota que la respuesta está hecha con IA?", "Solo si la copias sin más. Usa el prompt, cambia los datos entre corchetes y revisa que suene a ti antes de publicarla."),
]
faqh = ''.join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q, a in faq)
schema = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}, ensure_ascii=False)

os.makedirs(os.path.join(R, 'resenas'), exist_ok=True)
open(os.path.join(R, 'resenas/index.html'), 'w').write(head(
    "Cómo responder a una reseña negativa en Google: 5 ejemplos y un prompt de IA · WorthLens",
    "Ejemplos reales de respuesta a reseñas negativas para restaurante, peluquería, tienda, taller y clínica, y el prompt para que la IA te la escriba en 10 segundos.") + f'''
<script type="application/ld+json">{schema}</script>
<section class="hero2"><div class="in" style="display:block"><span class="kicker">Guía para autónomos y pymes</span><h1 style="max-width:18em">Cómo responder a una reseña negativa en Google (5 ejemplos + el prompt de IA)</h1><p class="lead">Una reseña de 1 estrella bien contestada vende más que diez de 5 estrellas sin respuesta. Aquí tienes las reglas, cinco ejemplos por tipo de negocio y el prompt para que la IA te la escriba en 10 segundos.</p></div></section>
<section class="band"><div class="in prose">
<h2>El prompt: tu respuesta en 10 segundos</h2>
<p>Cópialo en ChatGPT, Claude o Gemini, pega la reseña y cambia lo que va entre corchetes.</p>
<div class="prompt"><pre id="p0">{e(PROMPT)}</pre><button class="copy" data-t="p0">Copiar prompt</button></div>
<h2>Las 5 reglas de una buena respuesta</h2><ol>{reglas}</ol>
<h2>5 ejemplos listos para adaptar</h2>{ej}
</div></section>
<section class="band mist"><div class="in">
<h2>Haz que la IA lleve la atención al cliente por ti</h2>
<p class="muted" style="max-width:40em">Contestar reseñas es solo una de las tareas que puedes delegar. Si quieres montar el sistema completo (presupuestos, correos, redes y clientes), este es el curso que recomendamos para negocios:</p>
<div class="disc">{DISC}<span><b>Aviso de afiliación:</b> si compras a través de este enlace, WorthLens recibe una comisión y tú pagas lo mismo. Revisa en Hotmart el temario, el precio y la garantía antes de comprar.</span></div>
<div class="grid2"><div class="pick top"><span class="badge">Para automatizar tu negocio</span><h3>Automatiza Tu Negocio con Inteligencia Artificial</h3><div class="by">Ariel José Alegre</div><p>Curso online con casos prácticos por sector para aplicar la IA en tu empresa.</p><a class="btn-c" href="{curso}" rel="sponsored noopener" target="_blank">Pulsa aquí y accede al curso</a></div>
<div class="pick"><span class="badge">Gratis</span><h3>10 prompts para tu negocio</h3><div class="by">WorthLens</div><p>Presupuestos, posts, cobros, ofertas y más, listos para copiar.</p><a class="btn-c" href="/negocio/">Ver los 10 prompts</a></div></div>
</div></section>
<section class="band"><div class="in prose"><h2>Preguntas frecuentes</h2>{faqh}</div></section>
<script>{{for(const b of document.querySelectorAll('.copy')){{b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(document.getElementById(b.dataset.t).textContent);b.textContent='¡Copiado!';setTimeout(()=>b.textContent='Copiar prompt',1500)}}catch(err){{b.textContent='Selecciona y copia el texto'}}}})}}}}</script>
''' + FOOT)
print('resenas ok')
