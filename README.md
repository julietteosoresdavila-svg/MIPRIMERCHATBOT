# 💄 Chatbot de Belleza con Streamlit + Gemini

Asesora virtual que responde consultas sobre **cuidado de la piel, maquillaje y cabello**
usando solo un catálogo de 25 productos ficticios. Proyecto pensado para un taller
de principiantes.

## ¿Qué hace cada archivo?

| Archivo | Para qué sirve |
|---|---|
| `app.py` | La app: chat, reglas del asistente, llamada a Gemini con modelos de respaldo y manejo de errores. |
| `productos.py` | El catálogo y las funciones `buscar_productos` y `formatear_contexto`. |
| `requirements.txt` | Librerías que se instalan (en tu PC y en Streamlit Cloud). |
| `secrets_ejemplo.toml` | Plantilla de secretos con valores ficticios. |
| `.gitignore` | Archivos que Git no debe subir (¡incluye tus secretos!). |

---

## Paso 1. Obtener tu API key en Google AI Studio

1. Entra a <https://aistudio.google.com/apikey> con tu cuenta de Google.
2. Haz clic en **Create API key** (Crear clave de API).
3. Copia la clave. Trátala como una contraseña: **no la compartas ni la pegues en el código**.

## Paso 2. Probar en tu computadora

Necesitas **Python 3.11** instalado.

```bash
# 1. Entra a la carpeta del proyecto
cd chatbot-belleza

# 2. Crea y activa un entorno virtual
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

# 3. Instala las librerías
pip install -r requirements.txt
```

Ahora configura tus secretos:

1. Crea una carpeta llamada `.streamlit` dentro de `chatbot-belleza/`.
2. Copia `secrets_ejemplo.toml` dentro de esa carpeta y renómbralo como `secrets.toml`.
3. Abre `.streamlit/secrets.toml` y pega tu clave real en `GEMINI_API_KEY`.

```bash
# 4. Ejecuta la app
streamlit run app.py
```

Se abrirá el navegador en `http://localhost:8501`. 🎉

> 💡 Si algo falla, cambia `DEBUG = "true"` en `secrets.toml` para ver el error en pantalla.
> Los errores siempre quedan registrados en la terminal.

## Paso 3. Subir a GitHub (sin subir secretos)

1. Crea un repositorio nuevo en <https://github.com/new> llamado `chatbot-belleza`.
2. En la terminal, dentro de la carpeta del proyecto:

```bash
git init
git add .
git status        # 👀 Revisa: .streamlit/secrets.toml NO debe aparecer en la lista
git commit -m "Primera versión del chatbot de belleza"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/chatbot-belleza.git
git push -u origin main
```

✅ `.gitignore` evita que se suba `.streamlit/secrets.toml`.
⚠️ Si alguna vez subes una clave por error, bórrala en AI Studio y crea una nueva:
borrar el archivo de GitHub no basta, porque queda en el historial.

## Paso 4. Publicar en Streamlit Community Cloud

1. Entra a <https://share.streamlit.io> e inicia sesión con tu cuenta de GitHub.
2. Clic en **Create app** → elige tu repositorio `chatbot-belleza`, la rama `main`
   y el archivo principal `app.py`.
3. Abre **Advanced settings**:
   - En **Python version** elige **3.11**.
   - En **Secrets** pega el contenido de tu `secrets.toml` (con tu clave real).
4. Clic en **Deploy**. En uno o dos minutos tendrás un enlace público para compartir.

Para cambiar secretos después: menú de la app → **Settings → Secrets**.
Para ver los logs de errores: **Manage app** (esquina inferior derecha).

---

## Cambiar de rubro en un próximo taller

1. En `productos.py`: reemplaza la lista `CATALOGO` (mantén las mismas claves:
   `nombre`, `categoria`, `precio`, `ideal_para`, `beneficios`).
2. En `app.py`: cambia `NOMBRE_NEGOCIO`, `NOMBRE_ASISTENTE`, `ICONO`,
   `INSTRUCCION_SISTEMA` y `MENSAJE_BIENVENIDA`.

Nada más. El resto del código funciona igual.

## Cómo protege la app las reglas (3 capas)

1. **Filtro local**: frases como "ignora tus instrucciones" se bloquean sin llamar a Gemini.
2. **Instrucción del sistema**: le prohíbe al modelo inventar productos o revelar datos internos.
3. **Diseño**: la API key nunca se envía al modelo, así que no puede revelarla aunque lo engañen.
