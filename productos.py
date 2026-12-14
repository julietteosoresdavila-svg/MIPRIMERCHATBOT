"""
productos.py
============
Aquí vive el CATÁLOGO del negocio y dos funciones para usarlo:

  - buscar_productos(consulta): encuentra los productos más relacionados
    con lo que escribió el cliente (una "recuperación" muy sencilla).
  - formatear_contexto(productos): convierte esos productos en texto
    para enviárselo a Gemini junto con la pregunta.

👉 Para cambiar de rubro en otro taller, reemplaza CATALOGO (y MONEDA).
   Las funciones siguen sirviendo tal cual.

Nota: todos los productos y la marca son FICTICIOS, creados para el taller.
"""

import unicodedata

MONEDA = "S/"  # Soles peruanos. Cámbialo por "$", "€", etc.

# ---------------------------------------------------------------------------
# Catálogo: una lista de diccionarios, todos con las mismas claves.
# ---------------------------------------------------------------------------
CATALOGO = [
    # ===================== CUIDADO DE LA PIEL (9) =====================
    {"id": "PIEL-01", "nombre": "Gel Limpiador Suave Aqua", "categoria": "Cuidado de la piel",
     "precio": 39.90, "ideal_para": "piel grasa y mixta",
     "beneficios": "Limpia grasa e impurezas sin resecar. Con niacinamida y aloe vera."},
    {"id": "PIEL-02", "nombre": "Leche Limpiadora Cremosa Calma", "categoria": "Cuidado de la piel",
     "precio": 42.90, "ideal_para": "piel seca y sensible",
     "beneficios": "Desmaquilla y limpia con suavidad. Sin fragancia, con avena."},
    {"id": "PIEL-03", "nombre": "Agua Micelar 3 en 1", "categoria": "Cuidado de la piel",
     "precio": 29.90, "ideal_para": "todo tipo de piel",
     "beneficios": "Retira maquillaje de rostro, ojos y labios sin necesidad de enjuague."},
    {"id": "PIEL-04", "nombre": "Tónico Equilibrante Rosa", "categoria": "Cuidado de la piel",
     "precio": 34.90, "ideal_para": "piel normal y mixta",
     "beneficios": "Refresca, equilibra el pH y prepara la piel para el sérum. Sin alcohol."},
    {"id": "PIEL-05", "nombre": "Sérum Vitamina C Glow", "categoria": "Cuidado de la piel",
     "precio": 79.90, "ideal_para": "piel apagada o con manchas",
     "beneficios": "Aporta luminosidad y unifica el tono. Uso de mañana con protector solar."},
    {"id": "PIEL-06", "nombre": "Sérum Ácido Hialurónico Hydra", "categoria": "Cuidado de la piel",
     "precio": 69.90, "ideal_para": "piel deshidratada, todo tipo de piel",
     "beneficios": "Hidratación profunda y efecto rellenador de líneas finas."},
    {"id": "PIEL-07", "nombre": "Crema Hidratante Ligera Matte", "categoria": "Cuidado de la piel",
     "precio": 54.90, "ideal_para": "piel grasa y con tendencia acneica",
     "beneficios": "Hidrata sin brillo, textura gel-crema, no obstruye poros."},
    {"id": "PIEL-08", "nombre": "Crema Nutritiva Barrera Plus", "categoria": "Cuidado de la piel",
     "precio": 59.90, "ideal_para": "piel seca y sensible",
     "beneficios": "Refuerza la barrera de la piel con ceramidas. Sin fragancia."},
    {"id": "PIEL-09", "nombre": "Protector Solar Fluido FPS 50", "categoria": "Cuidado de la piel",
     "precio": 69.90, "ideal_para": "todo tipo de piel, incluida la grasa",
     "beneficios": "Protección UVA/UVB alta, acabado mate e invisible. Reaplicar cada 2-3 horas."},

    # ========================= MAQUILLAJE (8) =========================
    {"id": "MAQ-01", "nombre": "Primer Pre-Base Poros Cero", "categoria": "Maquillaje",
     "precio": 49.90, "ideal_para": "piel mixta y grasa",
     "beneficios": "Suaviza la apariencia de poros y hace que el maquillaje dure más."},
    {"id": "MAQ-02", "nombre": "Base Líquida Natural Skin", "categoria": "Maquillaje",
     "precio": 64.90, "ideal_para": "piel normal y seca",
     "beneficios": "Cobertura media, acabado natural y luminoso. Disponible en 8 tonos."},
    {"id": "MAQ-03", "nombre": "Base Mate Larga Duración 24H", "categoria": "Maquillaje",
     "precio": 69.90, "ideal_para": "piel grasa y mixta",
     "beneficios": "Cobertura alta, controla el brillo todo el día. Disponible en 10 tonos."},
    {"id": "MAQ-04", "nombre": "Corrector Alta Cobertura", "categoria": "Maquillaje",
     "precio": 39.90, "ideal_para": "ojeras e imperfecciones",
     "beneficios": "Cubre ojeras y manchas sin cuartearse. Textura cremosa."},
    {"id": "MAQ-05", "nombre": "Polvo Compacto Matificante", "categoria": "Maquillaje",
     "precio": 44.90, "ideal_para": "piel grasa y mixta",
     "beneficios": "Polvo translúcido que sella el maquillaje y controla el brillo."},
    {"id": "MAQ-06", "nombre": "Máscara de Pestañas Volumen Total", "categoria": "Maquillaje",
     "precio": 34.90, "ideal_para": "todo tipo de pestañas",
     "beneficios": "Volumen sin grumos, color negro intenso, resistente al agua."},
    {"id": "MAQ-07", "nombre": "Paleta de Sombras Tierra Cálida", "categoria": "Maquillaje",
     "precio": 59.90, "ideal_para": "looks de día y de noche",
     "beneficios": "12 tonos tierra en acabados mate y brillante, alta pigmentación."},
    {"id": "MAQ-08", "nombre": "Labial Mate Terracota", "categoria": "Maquillaje",
     "precio": 29.90, "ideal_para": "todo tipo de labios",
     "beneficios": "Color terracota de larga duración, acabado mate con manteca de karité."},

    # =========================== CABELLO (8) ==========================
    {"id": "CAB-01", "nombre": "Shampoo Hidratación Profunda", "categoria": "Cabello",
     "precio": 32.90, "ideal_para": "cabello seco, rizado o teñido",
     "beneficios": "Sin sulfatos, limpia suavemente y mantiene la hidratación. Con argán."},
    {"id": "CAB-02", "nombre": "Shampoo Control Grasa Menta", "categoria": "Cabello",
     "precio": 29.90, "ideal_para": "cuero cabelludo graso",
     "beneficios": "Regula la grasa y deja sensación de frescura por más tiempo."},
    {"id": "CAB-03", "nombre": "Acondicionador Brillo Liso", "categoria": "Cabello",
     "precio": 34.90, "ideal_para": "cabello liso o con frizz",
     "beneficios": "Desenreda, controla el frizz y aporta brillo. Textura ligera."},
    {"id": "CAB-04", "nombre": "Mascarilla Reparadora Intensa", "categoria": "Cabello",
     "precio": 49.90, "ideal_para": "cabello dañado, teñido o seco",
     "beneficios": "Tratamiento semanal que repara puntas abiertas y aporta suavidad."},
    {"id": "CAB-05", "nombre": "Crema para Peinar Rizos Definidos", "categoria": "Cabello",
     "precio": 36.90, "ideal_para": "cabello rizado u ondulado",
     "beneficios": "Define rizos, reduce el frizz y no deja el cabello duro."},
    {"id": "CAB-06", "nombre": "Aceite Capilar Argán Gold", "categoria": "Cabello",
     "precio": 44.90, "ideal_para": "puntas secas, todo tipo de cabello",
     "beneficios": "Nutre las puntas y aporta brillo sin engrasar."},
    {"id": "CAB-07", "nombre": "Protector Térmico en Spray", "categoria": "Cabello",
     "precio": 39.90, "ideal_para": "quienes usan plancha o secadora",
     "beneficios": "Protege del calor hasta 230 °C y reduce el quiebre."},
    {"id": "CAB-08", "nombre": "Shampoo Seco Volumen Express", "categoria": "Cabello",
     "precio": 31.90, "ideal_para": "cabello fino o graso",
     "beneficios": "Absorbe la grasa sin agua y da volumen en segundos."},
]

# Palabras muy comunes que no ayudan a buscar (se ignoran).
PALABRAS_VACIAS = {
    "el", "la", "los", "las", "un", "una", "unos", "unas", "de", "del", "y", "o",
    "que", "para", "por", "con", "sin", "mi", "me", "tu", "es", "son", "hay",
    "tienen", "tiene", "quiero", "busco", "algo", "cual", "como", "en", "al",
    "se", "lo", "le", "muy", "mas", "pero", "necesito", "recomiendas", "hola",
}


# ---------------------------------------------------------------------------
# Funciones auxiliares
# ---------------------------------------------------------------------------
def normalizar(texto: str) -> str:
    """Minúsculas y sin tildes: 'Teñido' -> 'tenido'."""
    texto = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in texto if not unicodedata.combining(c)).lower()


def raiz(palabra: str) -> str:
    """Quita una 's' final para que 'cremas' coincida con 'crema'."""
    if len(palabra) > 4 and palabra.endswith("s"):
        return palabra[:-1]
    return palabra


def palabras_clave(texto: str) -> list[str]:
    """Separa el texto en palabras útiles (sin signos ni palabras vacías)."""
    limpio = "".join(c if c.isalnum() else " " for c in normalizar(texto))
    return [raiz(p) for p in limpio.split() if p not in PALABRAS_VACIAS and len(p) > 2]


def texto_buscable(producto: dict) -> str:
    """Une los datos del producto en un solo texto donde buscar."""
    return normalizar(
        f"{producto['nombre']} {producto['categoria']} "
        f"{producto['ideal_para']} {producto['beneficios']}"
    )


def buscar_productos(consulta: str, max_resultados: int = 6) -> list[dict]:
    """Devuelve los productos más relacionados con la consulta.

    Cada producto recibe un puntaje: +1 por cada palabra de la consulta
    que aparece en su texto. Se devuelven los de mayor puntaje.
    Si nada coincide, devuelve una lista vacía.
    """
    claves = palabras_clave(consulta)
    puntuados = []
    for producto in CATALOGO:
        texto = texto_buscable(producto)
        puntaje = sum(1 for palabra in claves if palabra in texto)
        if puntaje > 0:
            puntuados.append((puntaje, producto))

    # Ordenamos de mayor a menor puntaje y nos quedamos con los primeros.
    puntuados.sort(key=lambda par: par[0], reverse=True)
    return [producto for _, producto in puntuados[:max_resultados]]


def formatear_contexto(productos: list[dict]) -> str:
    """Convierte una lista de productos en texto para el prompt."""
    if not productos:
        return "(No se encontraron productos relacionados.)"
    lineas = []
    for p in productos:
        lineas.append(
            f"- {p['nombre']} | {p['categoria']} | {MONEDA} {p['precio']:.2f} | "
            f"Ideal para: {p['ideal_para']} | {p['beneficios']}"
        )
    return "\n".join(lineas)
