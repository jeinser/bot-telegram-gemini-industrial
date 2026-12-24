import os
import telebot
from google import genai

# Configuracion de claves
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN", "COLOCA_TU_TOKEN_TELEGRAM_AQUI")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "COLOCA_TU_API_KEY_GEMINI_AQUI")

bot = telebot.TeleBot(TELEGRAM_TOKEN)
client = genai.Client(api_key=GEMINI_API_KEY)

print("=== BOT DE TELEGRAM CON GEMINI ENCENDIDO ===")
print("Abre tu bot en Telegram y enviale un mensaje...")

@bot.message_handler(commands=['start', 'help'])
def bienvenida(mensaje):
    bot.reply_to(
        mensaje,
        "Hola. Soy tu Asistente Tecnico Industrial con IA.\n"
        "Escribeme cualquier falla electrica, mecanica o consulta de automatizacion y te dare un diagnostico inmediato."
    )

@bot.message_handler(func=lambda message: True)
def responder_con_gemini(mensaje):
    bot.send_chat_action(mensaje.chat.id, 'typing')
    
    prompt = f"""Eres un ingeniero senior especialista en electricidad industrial, automatizacion (PLC) y mantenimiento.
Responde de forma clara, practica y directa (ideal para leer en el telefono) a la siguiente consulta o reporte de falla:

{mensaje.text}"""

    try:
        response = client.models.generate_content(
            model="models/gemini-3.5-flash-lite",
            contents=prompt
        )
        bot.reply_to(mensaje, response.text)
    except Exception as e:
        bot.reply_to(mensaje, "El servidor de IA esta ocupado en este momento. Por favor intenta de nuevo en unos segundos.")

# Mantener el bot escuchando mensajes continuamente
bot.infinity_polling()