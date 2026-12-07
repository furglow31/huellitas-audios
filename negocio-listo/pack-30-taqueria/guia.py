from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor

caps = [
 "¡Ya estamos abiertos! 🌮 Ven hoy por tus tacos recién hechos. Te esperamos de 11 am a 10 pm.",
 "Martes de 2x1 en tacos al pastor 🔥 Trae a alguien y compártelos (o no 😉).",
 "La pregunta del millón: ¿pastor o asada? Déjalo en los comentarios 👇",
 "Guarda este post para que siempre sepas a qué hora venir 🕒",
 "¿Lo sabías? El al pastor tiene raíces libanesas y corazón mexicano 🇲🇽 Comparte con quien ama los datos curiosos.",
 "Es martes y eso significa una cosa: ¡Taco Tuesday! 🌮 Pregunta por los precios especiales en caja.",
 "Nada nos hace más felices que un cliente contento ❤️ ¡Gracias por tus palabras!",
 "Estos son los favoritos de la casa. ¿Cuál vas a pedir hoy? 😋",
 "Una buena agua fresca acompaña cualquier taco 🥤 Hoy con $1 de descuento en tu orden.",
 "Equipo con cebolla vs. equipo sin cebolla 🧅 ¿De qué lado estás?",
 "El plan del fin de semana ya está resuelto 👨‍👩‍👧‍👦 Combo familiar para todos.",
 "¿Con prisa? Llama, pide y pasa por tu orden ⏱️",
 "Tortillas calientes y salsa del día: así se hace un buen taco 🔥",
 "¡Feliz cumpleaños! 🎂 Ven a celebrar y el primer taco va por nuestra cuenta.",
 "El viernes se antoja algo rico… y aquí te esperamos 🙌",
 "¿Verde o roja? 🌶️ Cuéntanos en los comentarios cuál es la tuya.",
 "Nuestros tacos de siempre, hechos como en casa 🌮",
 "Gracias por elegirnos una vez más 🙏 Etiquétanos en tus fotos para salir en nuestras historias.",
 "Detrás de cada taco hay un equipo que lo hace con cariño 👨‍🍳 ¡Salúdalos!",
 "Paga en efectivo y llévate 10% de descuento de lunes a jueves 💵",
 "Completa la frase en los comentarios: un buen taco necesita… 👇",
 "Aquí estamos 📍 Búscanos en Google Maps y ven a visitarnos.",
 "Tip del taquero: el limón, justo antes del primer mordisco 🍋",
 "¡Hay algo nuevo en el menú! 👀 Ven a probarlo y dinos qué te parece.",
 "Un buen taco se disfruta mejor bien acompañado 🍚🫘 ¿Qué pides tú?",
 "Hora feliz de 3 a 5 pm: 3 tacos de la casa por $8 ⏰",
 "Sin juzgar 😂 ¿Cuántos tacos te comes en una sentada?",
 "Gracias por ser parte de nuestra familia taquera ❤️ Sin ustedes no habría tacos.",
 "Para que no haya pretextos: aceptamos efectivo, tarjeta y pagos con el celular 💳",
 "El fin de semana sabe mejor con tacos 🌮 Trae a la familia y a los amigos.",
]
tags = "#tacos #taqueria #tacostime #comidamexicana #tacolovers #tacotuesday #antojitos #comidacallejera"

doc = SimpleDocTemplate("Guia-de-Textos-y-Hashtags.pdf", pagesize=letter, leftMargin=54, rightMargin=54, topMargin=54, bottomMargin=54,
                        title="Guía de textos y hashtags — 30 publicaciones para taquería", author="Negocio Listo")
dark, red = HexColor('#2B1D16'), HexColor('#C0392B')
h1 = ParagraphStyle('h1', fontName='Times-Bold', fontSize=22, leading=27, textColor=dark, spaceAfter=6)
p = ParagraphStyle('p', fontName='Helvetica', fontSize=11, leading=15, textColor=dark)
n = ParagraphStyle('n', fontName='Helvetica-Bold', fontSize=11, leading=15, textColor=red, spaceBefore=10)
small = ParagraphStyle('s', fontName='Helvetica-Oblique', fontSize=9.5, leading=13, textColor=HexColor('#6B6B6B'))
# reportlab base fonts lack emoji; strip them
import re
noemo = lambda s: re.sub(r'[\U0001F000-\U0001FFFF☀-➿‍️]', '', s).replace('  ', ' ').replace(' )', ')').strip()
story = [Paragraph("Guía de textos y hashtags", h1),
         Paragraph("Un texto para cada una de las 30 publicaciones. Copia, cambia lo que quieras y publica una al día. "
                   "Al final de cada texto pega los hashtags base y agrega uno de tu ciudad (por ejemplo #tacos" + "TuCiudad).", p),
         Spacer(1, 6), Paragraph("Hashtags base: " + tags, p),
         Paragraph("Consejo: puedes agregar emojis al pegar el texto en Instagram.", small)]
for i, c in enumerate(caps, 1):
    story.append(KeepTogether([Paragraph(f"Publicación {i:02d}", n), Paragraph(noemo(c), p)]))
story += [Spacer(1, 14), Paragraph("Promociones, precios y horarios son ejemplos: ajústalos a los de tu negocio. Usa solo reseñas de clientes reales.", small)]
doc.build(story)

# versión .txt con emojis, para copiar y pegar
with open("Textos-para-copiar.txt", "w", encoding="utf-8") as f:
    f.write("TEXTOS PARA COPIAR — 30 publicaciones para taquería (Negocio Listo)\n\n")
    for i, c in enumerate(caps, 1):
        f.write(f"{i:02d}. {c}\n{tags} #tacosTuCiudad\n\n")
