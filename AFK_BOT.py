import time
import random
import threading
import os
from flask import Flask
from javascript import require, On, AsyncTask

# --- 1. CONFIGURAZIONE SERVER WEB PER RENDER ---
app = Flask(__name__)

@app.route('/')
def home():
    return "Il bot di Minecraft è attivo e funzionante!", 200

def run_web_server():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)


# --- 2. CONFIGURAZIONE BOT MINECRAFT (DA VARIABILI D'AMBIENTE) ---
mineflayer = require('mineflayer')

# Leggiamo i dati impostati su Render. Se non li trova, usa dei valori di default.
BOT_OPTIONS = {
    'host': os.environ.get('MINECRAFT_HOST'),
    'port': int(os.environ.get('MINECRAFT_PORT', 25565)),
    'username': os.environ.get('MINECRAFT_USERNAME', 'Python_AFK_Bot')
}

def create_bot():
    # Controllo di sicurezza: se non hai inserito l'IP su Render, ferma il bot
    if not BOT_OPTIONS['host']:
        print("⚠️ ERRORE: Non hai impostato la variabile MINECRAFT_HOST su Render!")
        return

    print(f"Avvio del bot verso {BOT_OPTIONS['host']}:{BOT_OPTIONS['port']}...")
    bot = mineflayer.createBot(BOT_OPTIONS)

    @On(bot, 'spawn')
    def on_spawn(*args):
        print(f"[{bot.username}] Entrato nel server con successo!")
        
        @AsyncTask(start=True)
        def move_loop(task):
            actions = ['forward', 'back', 'jump']
            while True:
                if not bot or not bot.entity:
                    break
                random_action = random.choice(actions)
                bot.setControlState(random_action, True)
                time.sleep(1)
                if bot and bot.entity:
                    bot.setControlState(random_action, False)
                time.sleep(5)

    @On(bot, 'end')
    def on_end(*args):
        print("Il bot è stato disconnesso. Riconnessione in 10 secondi...")
        time.sleep(10)
        create_bot()

    @On(bot, 'error')
    def on_error(this, err):
        print(f"Errore: {err}")

# --- 3. AVVIO DEI SERVIZI ---
if __name__ == "__main__":
    web_thread = threading.Thread(target=run_web_server)
    web_thread.daemon = True
    web_thread.start()

    create_bot()

    while True:
        time.sleep(1)
