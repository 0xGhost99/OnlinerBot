import time
import random
import threading
from flask import Flask
from javascript import require, On, AsyncTask

# --- 1. CONFIGURAZIONE SERVER WEB PER RENDER ---
# Render ha bisogno di un server web attivo, altrimenti spegne l'applicazione.
app = Flask(__name__)

@app.route('/')
def home():
    return "Il bot di Minecraft è attivo e funzionante!", 200

def run_web_server():
    # Render assegna automaticamente una porta tramite la variabile d'ambiente PORT
    import os
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)


# --- 2. CONFIGURAZIONE BOT MINECRAFT ---
mineflayer = require('mineflayer')

BOT_OPTIONS = {
    'host': 'IP_DEL_TUO_SERVER',  # Cambia con l'IP del tuo server
    'port': 25565,                 
    'username': 'Python_AFK_Bot',  
}

def create_bot():
    print("Avvio del bot in corso...")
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

# --- 3. AVVIO DI ENTRAMBI I SERVIZI ---
if __name__ == "__main__":
    # Avvia il server web in un thread separato in background
    web_thread = threading.Thread(target=run_web_server)
    web_thread.daemon = True
    web_thread.start()

    # Avvia il bot di Minecraft
    create_bot()

    # Mantiene il processo principale attivo
    while True:
        time.sleep(1)
