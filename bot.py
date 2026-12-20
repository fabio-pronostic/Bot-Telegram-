import os
import threading
import logging
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text('Salue Bot !')

def run_http_server():
    server = HTTPServer(('0.0.0.0', 10000), BaseHTTPRequestHandler)
    server.serve_forever()

def main() -> None:
    token = os.environ.get('TOKEN_MANQUANT')
    if not token:
        raise ValueError('TOKEN manquant')
    
    application = Application.builder().token(token).build()
    application.add_handler(CommandHandler('start', start))
    
    threading.Thread(target=run_http_server, daemon=True).start()
    application.run_polling()

if __name__ == '__main__':
    main()
