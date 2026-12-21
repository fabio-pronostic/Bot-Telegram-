import os
import threading
import logging
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Bot en ligne !')

class HealthCheckHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

def run_http_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(('0.0.0.0.0', port), HealthCheckHandler)
    server.serve_forever()

def main() -> None:
    token = os.environ.get('BOT_TOKEN')
    if not token:
        raise ValueError("BOT_TOKEN manquant dans les variables d'environnement.")



    application = Application.builder().token(token).build()
    application.add_handler(CommandHandler('start', start))

    threading.Thread(target=run_http_server, daemon=True).start()
    print("Serveur HTTP démarré. Démarrage du polling Telegram...")
    application.run_polling()

if __name__ == '__main__':
    main()
