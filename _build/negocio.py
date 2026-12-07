"""Página de aterrizaje del nicho autónomos y pymes (palabra clave NEGOCIO): /negocio/
Uso: python3 _build/negocio.py .   (antes de _build/base.py)"""
import sys, os, html, json
R = sys.argv[1]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py')).read()
ns = {}; exec(compile(src.split("index=head(")[0], 'b', 'exec'), ns)
head, FOOT, DISC = ns['head'], ns['FOOT'], ns['DISC']
e = html.escape
HL = json.load(open(os.path.join(R, 'data/hotlinks.json')))
def hot(k, fallback):
    return (HL.get(k) or {}).get('hotlink') or fallback

P = [
 ("Presupuesto en 1 minuto", "Eres mi asistente comercial. Redacta un presupuesto claro para [cliente] por [servicio o producto]: descripción, plazos, precio [precio] con IVA desglosado y condiciones de pago. Tono profesional y cercano."),
 ("Responder a una reseña de Google", "Responde a esta reseña de mi negocio [tipo de negocio]: [pega la reseña]. Agradece, si es negativa reconoce el problema sin excusas y ofrece una solución. Máximo 80 palabras."),
 ("Posts de toda la semana", "Dame 5 publicaciones para Instagram de un negocio de [sector] en [ciudad]: gancho en la primera frase, texto de 60 palabras, llamada a la acción y 3 hashtags locales."),
 ("Recordar un pago sin incomodar", "Escribe un mensaje amable para recordar a [cliente] que tiene pendiente la factura [número] de [importe], vencida el [fecha]. Firme pero cordial, máximo 70 palabras."),
 ("Describir un producto que venda", "Escribe la descripción de [producto] para mi web: para quién es, 3 beneficios concretos, qué incluye y una frase final que invite a comprar. Sin exagerar."),
 ("Preguntas frecuentes de clientes", "Estas son las preguntas que más me hacen los clientes: [lista]. Redacta respuestas claras y breves para ponerlas en mi web y en WhatsApp Business."),
 ("Oferta de temporada", "Propón 3 ofertas para [mes o fecha especial] en mi negocio de [sector], con margen razonable, y escribe el mensaje para anunciar la mejor en redes y por WhatsApp."),
 ("Correo para captar clientes", "Escribe un correo corto para presentar mi servicio [servicio] a [tipo de empresa] de [zona]. Problema que les resuelvo, prueba concreta y una pregunta final fácil de contestar."),
 ("Resumen de una reunión", "Resume estas notas de reunión en: decisiones, tareas con responsable y fecha, y dudas pendientes. Notas: [pega las notas]"),
 ("Plan de marketing del mes", "Hazme un plan de marketing de 4 semanas para mi negocio de [sector] con presupuesto [presupuesto] €: objetivo, acciones por semana, canal y cómo medir si funciona."),
]
cards = ''.join(f'<div class="prompt"><h3>{i+1}. {e(t)}</h3><pre id="p{i}">{e(p)}</pre><button class="copy" data-t="p{i}">Copiar prompt</button></div>' for i, (t, p) in enumerate(P))

C = [
 dict(name="Automatiza Tu Negocio con Inteligencia Artificial", by="Ariel José Alegre", badge="Para automatizar tareas",
      txt="Curso online con casos prácticos por sector para aplicar la IA en tu empresa. Valoración en Hotmart: ★ 5,0 (1 reseña, consultada el 6/12/2026).",
      url=hot('Y88610966F', 'https://go.hotmart.com/N108729343C')),
 dict(name="Curso Aiwhiz: IA para tu negocio", by="Aiwhiz", badge="Para ir en ratos libres",
      txt="Lecciones de menos de 5 minutos, cada una con su plantilla lista para usar. Pensado para quien no tiene tiempo de sentarse a estudiar.",
      url=hot('aiwhiz', 'https://go.hotmart.com/X108684375H')),
]
picks = ''.join(f'''<div class="pick{' top' if i == 0 else ''}"><span class="badge">{e(c['badge'])}</span><h3>{e(c['name'])}</h3><div class="by">{e(c['by'])}</div><p>{e(c['txt'])}</p><a class="btn-c" href="{c['url']}" rel="sponsored noopener" target="_blank">Pulsa aquí y accede al curso</a></div>''' for i, c in enumerate(C))

os.makedirs(os.path.join(R, 'negocio'), exist_ok=True)
open(os.path.join(R, 'negocio/index.html'), 'w').write(head(
    "IA para autónomos y pymes: 10 prompts gratis para tu negocio · WorthLens",
    "10 prompts listos para copiar: presupuestos, reseñas de Google, posts, cobros y más. Y los cursos de IA para negocio que recomendamos.") + f'''
<section class="hero2"><div class="in" style="display:block"><span class="kicker">Para autónomos y pymes · gratis</span><h1 style="max-width:16em">La IA como tu primer empleado: 10 prompts para tu negocio</h1><p class="lead">Presupuestos, reseñas, posts y cobros en segundos. Cópialos en ChatGPT, Claude o Gemini y cambia lo que va entre corchetes.</p></div></section>
<section class="band"><div class="in prose">{cards}</div></section>
<section class="band mist"><div class="in">
<h2>¿Quieres que la IA trabaje por ti de verdad?</h2>
<p class="muted" style="max-width:40em">Los prompts te ahorran minutos. Un curso te enseña a montar el sistema completo. Estos son los dos que recomendamos para negocio:</p>
<div class="disc">{DISC}<span><b>Aviso de afiliación:</b> si compras a través de estos enlaces, WorthLens recibe una comisión y tú pagas lo mismo. Revisa en Hotmart el temario, el precio y la garantía antes de comprar.</span></div>
<div class="grid2">{picks}</div>
<p class="note">¿Te han puesto una reseña negativa? <a href="/resenas/">Cómo responderla, con 5 ejemplos</a>. ¿Prefieres comparar más opciones? <a href="/#vender">Ver todos los cursos de IA para negocio</a>.</p>
</div></section>
<script>{{for(const b of document.querySelectorAll('.copy')){{b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(document.getElementById(b.dataset.t).textContent);b.textContent='¡Copiado!';setTimeout(()=>b.textContent='Copiar prompt',1500)}}catch(err){{b.textContent='Selecciona y copia el texto'}}}})}}}}</script>
''' + FOOT)
print('negocio ok')
