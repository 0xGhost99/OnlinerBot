import time
import random
from javascript import require, On, AsyncTask

# Importiamo mineflayer tramite il bridge javascript
mineflayer = require('mineflayer')

# Configurazione del bot
BOT_OPTIONS = {
    'host': 'IP_DEL_TUO_SERVER',  # Cambia con l'IP del tuo server
    'port': 25565,                 # Cambia la porta se necessario
    'username': 'Python_AFK_Bot',  # Nome del bot
    # 'version': '1.20.1'         # Togli il commento (#) se vuoi forzare una versione
}

def create_bot():
    print("Avvio del bot in corso...")
    bot = mineflayer.createBot(BOT_OPTIONS)

    @On(bot, 'spawn')
    def on_spawn(*args):
        print(f"[{bot.username}] Entrato nel server con successo!")
        
        # Avviamo il loop del movimento in un thread separato (asincrono)
        @AsyncTask(start=True)
        def move_loop(task):
            actions = ['forward', 'back', 'jump']
            
            while True:
                # Se il bot è stato disconnesso nel frattempo, ferma il loop
                if not bot or not bot.entity:
                    break
                    
                # Sceglie un'azione casuale
                random_action = random.choice(actions)
                
                # Attiva il movimento
                bot.setControlState(random_action, True)
                time.sleep(1) # Muoviti per 1 secondo
                
                # Ferma il movimento
                if bot and bot.entity:
                    bot.setControlState(random_action, False)
                
                # Aspetta 5 secondi prima del prossimo movimento
                time.sleep(5)

    @On(bot, 'end')
    def on_end(*args):
        print("Il bot è stato disconnesso. Tentativo di riconnessione in 10 secondi...")
        time.sleep(10)
        create_bot()

    @On(bot, 'error')
    def on_error(this, err):
        print(f"Errore: {err}")

# Avvia il bot per la prima volta
create_bot()

# Mantiene il programma Python attivo in background
while True:
    time.sleep(1)