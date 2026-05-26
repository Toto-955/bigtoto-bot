import logging
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, ChatMemberHandler

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN", "METS_TON_TOKEN_ICI")

# ─── Message de bienvenue canal GRATUIT ───────────────────────────────────────
WELCOME_FREE = """
👋 Bienvenue sur *BIGTOTO369* — Canal Gratuit !

Heureux de t'accueillir dans la famille 🎩✨

Ici tu vas recevoir :
✅ Des pronostics gratuits
✅ Un aperçu de notre méthode
✅ Les matchs du moment

━━━━━━━━━━━━━━━━━━━━━
🔥 *Tu veux aller plus loin ?*
Nos membres VIP ont un taux de réussite de *87%* sur leurs paris.

👇 *Choisis ton pack ci-dessous* 👇
"""

# ─── Message de bienvenue canal VIP (Basic, Rare, Alpha, Tennis) ──────────────
WELCOME_VIP = """
🎉 Bienvenue dans le groupe *VIP BIGTOTO369* !

Tu fais maintenant partie de l'élite 👑

📋 *Rappel des règles :*
• Respecte les autres membres
• Ne partage pas les pronostics hors du groupe
• Pose tes questions directement ici

━━━━━━━━━━━━━━━━━━━━━
📱 *Support & Contact :*
Telegram : @totomagicien
Instagram : @pronototo_6

Bons paris à toi 🍀
"""

PACKS_KEYBOARD = InlineKeyboardMarkup([
    [InlineKeyboardButton("⚖️ Basic VIP — 10€/mois", url="https://buy.stripe.com/aFa9AU0bS6d11xY1jQ8so09")],
    [InlineKeyboardButton("💎 Rare VIP — 30€/mois", url="https://buy.stripe.com/bJe14oe2I7h56SigeK8so0b")],
    [InlineKeyboardButton("👑 Alpha VIP — 50€/mois", url="https://buy.stripe.com/5kQ14ogaQ58X2C2bYu8so0d")],
    [InlineKeyboardButton("🌐 Voir le site complet", url="https://bigtoto369.org")],
])


async def greet_new_member(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Déclenché quand un nouveau membre rejoint un groupe/canal."""
    result = update.chat_member

    if result is None:
        return

    old_status = result.old_chat_member.status
    new_status = result.new_chat_member.status

    # L'utilisateur vient de rejoindre (pas un admin qui s'ajoute)
    if old_status in ("left", "kicked") and new_status == "member":
        user = result.new_chat_member.user
        chat = result.chat
        chat_username = (chat.username or "").lower()

        # Détecter si c'est le canal gratuit ou VIP
        free_channels = ["greenevereryday", "greenevryday", "greeneveryday"]
        is_free = any(fc in chat_username for fc in free_channels)

        if is_free:
            await context.bot.send_message(
                chat_id=chat.id,
                text=WELCOME_FREE.replace("{first_name}", user.first_name or "ami"),
                parse_mode="Markdown",
                reply_markup=PACKS_KEYBOARD,
            )
        else:
            await context.bot.send_message(
                chat_id=chat.id,
                text=WELCOME_VIP.replace("{first_name}", user.first_name or "ami"),
                parse_mode="Markdown",
            )

        logger.info(f"Nouveau membre : {user.first_name} dans {chat.title}")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Commande /start — message d'accueil en DM."""
    await update.message.reply_text(
        "👋 Salut ! Je suis le bot officiel *BIGTOTO369* 🎩\n\n"
        "Ajoute-moi dans tes groupes Telegram et j'accueillerai automatiquement "
        "chaque nouveau membre avec un message personnalisé.\n\n"
        "🌐 Site : https://bigtoto369.org\n"
        "📱 Contact : @totomagicien",
        parse_mode="Markdown",
    )


async def packs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Commande /packs — affiche les packs disponibles."""
    await update.message.reply_text(
        "🎯 *Nos packs BIGTOTO369 :*\n\n"
        "⚖️ *Basic VIP* — 10€/mois\n3-5 pronostics/jour · Football & Basketball\n\n"
        "💎 *Rare VIP* — 30€/mois\n5-8 pronostics/jour · Tous sports · Cotes 2.50\n\n"
        "👑 *Alpha VIP* — 50€/mois\n10+ pronostics/jour · Tous sports + eSports · E-books inclus\n\n"
        "🎾 *Pack Tennis* — Accès via Melbet (code : *Alphatoto*)\n\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "💳 Paiement sécurisé par Stripe ou Binance Pay",
        parse_mode="Markdown",
        reply_markup=PACKS_KEYBOARD,
    )


def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # Handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("packs", packs))
    app.add_handler(ChatMemberHandler(greet_new_member, ChatMemberHandler.CHAT_MEMBER))

    logger.info("✅ Bot BIGTOTO369 démarré !")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
