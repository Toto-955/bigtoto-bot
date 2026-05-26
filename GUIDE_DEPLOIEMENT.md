# 🤖 Guide déploiement Bot BIGTOTO369

## ÉTAPE 1 — Créer ton bot Telegram (5 min)

1. Ouvre Telegram, cherche **@BotFather**
2. Envoie `/newbot`
3. Donne un nom : `BIGTOTO369 Bot`
4. Donne un username : `bigtoto369_bot`
5. **Copie le TOKEN** qu'il te donne (ex: `7123456789:AAFxxxxx`)

---

## ÉTAPE 2 — Mettre le bot Admin dans tes groupes

Dans chacun de tes groupes Telegram :
1. Ouvre les paramètres du groupe
2. **Ajouter un admin** → cherche ton bot
3. Active **"Ajouter des membres"** et **"Voir les membres"**

Groupes à configurer :
- @GREENEVERERYDAY (gratuit)
- @totomagicien_basic
- @totomagicien_tennis
- @totomagicien_rare
- @totomagicien_alpha

---

## ÉTAPE 3 — Déployer sur Railway (gratuit)

1. Va sur **https://railway.app**
2. Crée un compte (avec GitHub)
3. Crée un nouveau projet → **"Deploy from GitHub repo"**
4. Upload les fichiers de ce dossier sur GitHub
   (ou utilise "Empty project" et glisse les fichiers)

### ⚙️ Variable d'environnement OBLIGATOIRE :
Dans Railway → ton projet → **Variables** :
```
BOT_TOKEN = 7123456789:AAFxxxxx  ← ton token BotFather
```

5. Clique **Deploy** → Railway lance le bot automatiquement

---

## ÉTAPE 4 — Activer les "Chat Member Updates"

Dans **@BotFather** :
1. `/mybots` → sélectionne ton bot
2. **Bot Settings** → **Group Privacy** → **Turn off**

C'est indispensable pour que le bot détecte les nouveaux membres !

---

## Ce que fait le bot

| Situation | Action du bot |
|-----------|--------------|
| Nouveau membre dans @GREENEVERERYDAY | Message de bienvenue + boutons pour acheter les packs |
| Nouveau membre dans un groupe VIP | Message de bienvenue VIP avec les règles |
| Commande `/start` en DM | Présentation du bot |
| Commande `/packs` | Affiche tous les packs avec liens Stripe |

---

## Besoin d'aide ?

Si tu bloques sur une étape, partage l'étape exacte et je t'aide !
