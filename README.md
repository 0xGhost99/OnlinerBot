# 🤖 Minecraft Anti-AFK Bot (Python)

Un semplice bot per Minecraft scritto in **Python** (sfruttando il bridge `mineflayer`) progettato per rimanere connesso a un server, muoversi nell'hub/lobby ed evitare il rilevamento AFK (**Anti-AFK kick**). È ideale per mantenere attivi i server hostati su piattaforme gratuite (come Aternos) che vanno in shutdown quando non ci sono giocatori online.

---

## ✨ Funzionalità

* 🏃‍♂️ **Movimento Casuale:** Il bot cammina avanti, indietro o salta a intervalli regolari per simulare un giocatore attivo.
* 🔄 **Auto-Riconnessione:** Se il server si riavvia o il bot viene disconnesso, lo script tenta automaticamente di rientrare dopo 10 secondi.
* 🪶 **Leggero:** Consuma pochissime risorse rispetto a un client Minecraft classico aperto in background.

---

## 🛠️ Requisiti

Prima di avviare il bot, assicurati di avere installato sul tuo computer:
* [Python 3.8 o superiore](https://www.python.org/)
* [Node.js](https://nodejs.org/) (richiesto in background dalla libreria `javascript`)

---

## 🚀 Installazione e Configurazione

### 1. Clona la repository
```bash
git clone [https://github.com/IL_TUO_USERNAME/NOME_REPOSITORIO.git](https://github.com/IL_TUO_USERNAME/NOME_REPOSITORIO.git)
cd NOME_REPOSITORIO