# Bot Asistente Técnico Industrial en Telegram con Google Gemini

Bot conversacional desarrollado en Python que integra la **API de Telegram (`pyTelegramBotAPI`)** con **Google Gemini (`google-genai`)** para brindar soporte técnico inmediato en campo sobre electricidad industrial, variadores de frecuencia (VFD), PLC y mantenimiento electromecánico.

## Funcionalidades Principales
* **Asistencia Remota en Tiempo Real:** Consulta fallas desde dispositivos móviles o escritorio con respuestas técnicas estructuradas y listas de chequeo de seguridad.
* **Ingeniería de Prompts Especializada:** Configurado con rol de ingeniero senior para diagnosticar protecciones, mediciones de aislamiento y protocolos de revisión.
* **Resiliencia en Producción:** Manejo de excepciones (`try/except`) y estados de escritura (`typing`) para una experiencia de usuario fluida.

## Tecnologías Utilizadas
* **Lenguaje:** Python 3
* **Inteligencia Artificial:** Google Gemini API (`google-genai`)
* **Mensajería e Integración:** Telegram Bot API (`pyTelegramBotAPI`)

## Cómo ejecutarlo
1. Clona este repositorio e instala las dependencias:
   ```bash
   pip install google-genai pyTelegramBotAPI
   ```
2. Crea tu bot en Telegram usando `@BotFather` y configura tus claves en las variables de entorno del sistema (`TELEGRAM_TOKEN` y `GEMINI_API_KEY`).
3. Ejecuta el servidor del bot:
   ```bash
   python bot_asistente_telegram.py
   ```
