import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# --- Logging setup ---
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

# --- START / ENTRY ---
async def entry(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("Start ▶️", callback_data="main_start")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "👋 Welcome to *DigitalNerdHQ*.\n\n"
        "Tap *Start* to start exploring our service.",
        reply_markup=reply_markup,
        parse_mode="Markdown"
    )

# --- MAIN MENU ---
async def show_main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE, username: str):
    keyboard = [
        [InlineKeyboardButton("🚀 Join DigitalNerdHQ Vault", callback_data="vault")],
        [InlineKeyboardButton("👨‍🏫 1:1 Mentorship Guide", callback_data="mentorship")],
        [InlineKeyboardButton("🛠 Fiverr Account Management", callback_data="fiverr_mgmt")],
        [InlineKeyboardButton("⭐ Marketplace Review", callback_data="unavailable")],
        [InlineKeyboardButton("🎥 Fiverr Course Video", callback_data="unavailable")],
        [InlineKeyboardButton("✨ Get a Freelancer Account", callback_data="freelancer_account")],
        [InlineKeyboardButton("📊 Forex Signals", callback_data="forex_signals")],
        [InlineKeyboardButton("📞 Contact Live Support", url="https://t.me/Hon_joshuaa")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.callback_query.edit_message_text(
        f"👋 Hello *{username}*, welcome to *DigitalNerdHQ*.\n\n"
        "Start exploring our services below:",
        reply_markup=reply_markup,
        parse_mode="Markdown"
    )

# --- CALLBACK HANDLER ---
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    # --- MAIN START ---
    if data == "main_start":
        username = query.from_user.first_name or query.from_user.username
        await show_main_menu(update, context, username)
        return

    # --- VAULT ---
    if data == "vault":
        keyboard = [
            [InlineKeyboardButton("💬 Free Whatsapp Community", url="https://chat.whatsapp.com/JABQKMedosd94nbx31qK1Z")],
            [InlineKeyboardButton("📢 Free Telegram Community", url="https://t.me/DigitalNerdHQ")],
            [InlineKeyboardButton("🔒 Discord Vault (Coming Soon)", callback_data="coming_soon")],
            [InlineKeyboardButton("⬅️ Back", callback_data="main_start"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "🌍 Are you looking for a place to connect, grow and make a real impact?\n\n"
            "🚀 *Join Our Community - Be Part of Something Meaningful!*",
            reply_markup=reply_markup,
            parse_mode="Markdown"
        )

    # --- MENTORSHIP OPTIONS ---
    if data == "mentorship":
        keyboard = [
            [InlineKeyboardButton("💼 Freelancing Basis", callback_data="mentorship_freelancing")],
            [InlineKeyboardButton("🎯 Fiverr Guide", callback_data="mentorship_fiverr")],
            [InlineKeyboardButton("🖊 Upwork Guide", callback_data="mentorship_upwork")],
            [InlineKeyboardButton("🔥 Combo Plan", callback_data="mentorship_combo")],
            [InlineKeyboardButton("⬅️ Back", callback_data="main_start"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text("📘 Choose a mentorship program:", reply_markup=InlineKeyboardMarkup(keyboard))

    if data == "mentorship_freelancing":
        text = (
            "📚 *Freelancing Basis*\n\n"
            "- Freelancing essential\n"
            "- Freelancing overview\n"
            "- Managing order & communication\n"
            "- Create a niche based profile\n"
            "- Grow your freelance business\n"
            "- Marketing your service as a freelancer\n\n"
            "💰 Price: #70,000 (5 days program scheduled over 1 month)"
        )
        keyboard = [
            [InlineKeyboardButton("Get Started Now (Coming Soon)", callback_data="coming_soon")],
            [InlineKeyboardButton("⬅️ Back", callback_data="mentorship"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

    if data == "mentorship_fiverr":
        text = (
            "📚 *Fiverr Guide*\n\n"
            "- Fiverr fundamentals\n"
            "- Creation of a standard Fiverr account\n"
            "- Fiverr market evaluation\n"
            "- Strategies to rank and make sales\n"
            "- How to evaluate profitable side gigs\n"
            "- Buyer to seller interactions (upselling)\n"
            "- Job outsourcing techniques\n"
            "- Fiverr payment methods\n"
            "- Q&A session\n\n"
            "💰 Price: #100,000 (2 months intensive program)"
        )
        keyboard = [
            [InlineKeyboardButton("Get Started Now (Coming Soon)", callback_data="coming_soon")],
            [InlineKeyboardButton("⬅️ Back", callback_data="mentorship"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

    if data == "mentorship_upwork":
        text = (
            "📚 *Upwork Guide*\n\n"
            "- Upwork overview\n"
            "- Profile creation & optimization\n"
            "- Hacking the Upwork algorithm\n"
            "- Evaluating profitable gigs\n"
            "- Buyer to seller interactions\n"
            "- Pitch to target jobs\n"
            "- Proposal hacks\n"
            "- Payment methods\n"
            "- Q&A session\n\n"
            "💰 Price: #100,000 (2 months intensive program)"
        )
        keyboard = [
            [InlineKeyboardButton("Get Started Now (Coming Soon)", callback_data="coming_soon")],
            [InlineKeyboardButton("⬅️ Back", callback_data="mentorship"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

    if data == "mentorship_combo":
        text = (
            "📚 *Combo Plan*\n\n"
            "- All benefits from Fiverr Guide\n"
            "- All benefits from Upwork Guide\n"
            "- Free Private Discord Vault access\n"
            "- Exclusive proposal hacks & ranking tips\n"
            "- Payment methods\n"
            "- Q&A session\n\n"
            "💰 Price: #150,000 (3 months intensive program)"
        )
        keyboard = [
            [InlineKeyboardButton("Get Started Now (Coming Soon)", callback_data="coming_soon")],
            [InlineKeyboardButton("⬅️ Back", callback_data="mentorship"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

    # --- FIVERR MANAGEMENT ---
    if data == "fiverr_mgmt":
        text = (
            "🛠 *Fiverr Management Rules*\n\n"
            "Why choose *DigitalNerdHQ*:\n"
            "1. Expertise and experience\n"
            "2. Transparency and accountability\n"
            "3. Proper Risk management\n\n"
            "💰 *Minimum Start:* $550 (non-refundable 20% by the platform)\n\n"
            "📊 *Profit Split:* 50:50 from order inflow date and lasts as long as the account exists\n\n"
            "⚙️ *Management Fee:* 150,000 (covers all necessary maintenance except payment methods)\n\n"
            "💳 *Payment Method:* Linked only by DigitalNerdHQ team\n\n"
            "📌 *Note:* Both parties have access to the account."
        )
        keyboard = [
            [InlineKeyboardButton("Contact Account Manager", url="https://t.me/Hon_joshuaa")],
            [InlineKeyboardButton("⬅️ Back", callback_data="main_start"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

    # --- FREELANCER ACCOUNT ---
    if data == "freelancer_account":
        keyboard = [
            [InlineKeyboardButton("Basic Package", callback_data="freelancer_basic")],
            [InlineKeyboardButton("Standard Package", callback_data="freelancer_standard")],
            [InlineKeyboardButton("Premium Package", callback_data="freelancer_premium")],
            [InlineKeyboardButton("⬅️ Back", callback_data="main_start"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text("💼 Choose a freelancer account package:", reply_markup=InlineKeyboardMarkup(keyboard))

    if data == "freelancer_basic":
        text = (
            "🔹 *Basic Package*\n\n"
            "Here, you will be getting:\n"
            "- 2 Optimized Fiverr Accounts\n\n"
            "💰 *Price:*\n"
            "- New Accounts: #10,000\n"
            "- Old Accounts: #15,000"
        )
        keyboard = [
            [InlineKeyboardButton("Get Started Now", url="https://wa.link/0pu3lc")],
            [InlineKeyboardButton("⬅️ Back", callback_data="freelancer_account"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

    if data == "freelancer_standard":
        text = (
            "🔸 *Standard Package*\n\n"
            "Here, you will be getting:\n"
            "- 3 Optimized Fiverr Accounts\n"
            "- Bonus: Niche Recommendation\n\n"
            "💰 *Price:*\n"
            "- New Accounts: #15,000\n"
            "- Old Accounts: #20,000"
        )
        keyboard = [
            [InlineKeyboardButton("Get Started Now", url="https://wa.link/70ftky")],
            [InlineKeyboardButton("⬅️ Back", callback_data="freelancer_account"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

    if data == "freelancer_premium":
        text = (
            "🌟 *Premium Package*\n\n"
            "Here, you will be getting:\n"
            "- 5 Optimized Fiverr Accounts\n"
            "- Bonus: Niche Recommendation + Ranking Tips\n\n"
            "💰 *Price:* #30,000"
        )
        keyboard = [
            [InlineKeyboardButton("Get Started Now", url="https://wa.link/r070om")],
            [InlineKeyboardButton("⬅️ Back", callback_data="freelancer_account"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

    # --- FOREX SIGNALS ---
    if data == "forex_signals":
        text = (
            "📊 *Welcome to the FOREX SIGNAL Section!*\n\n"
            "Before proceeding with your payment, please read the Terms and Conditions carefully to ensure you understand everything included with your membership.\n\n"
             "💎 *VIP Terms & Conditions*\n\n"
            "As a VIP member, you'll receive full guidance on managing trades, including:\n"
            "1. Entry points, Stop Loss (SL), and Take Profit (TP)\n"
            "2. When to cut losses or break even\n"
            "3. When to take partial profits\n"
            "4. Ongoing tips and strategies to help grow your account\n\n"
            "Please note:\n"
            "❌ No refunds will be issued after payment\n"
            "🕒 Complaints are only accepted after 1 full month of following all trading rules\n"
            "💱 We trade Currency Pairs, Indices, and Crypto\n"
            "📈 You’ll receive 1–3 high-quality signals per day (minimum)\n\n"
            "Once your subscription ends, access will be removed automatically\n\n"
            "🎯 *Target win rate:* 87%\n\n"
            "💎 *Exclusive Benefits:*\n"
            "✅ FREE access to DigitalnerdHQVault\n"
            "✅ Priority support & exclusive updates\n\n"
            "🚀 Join our VIP community today!"
        )
        keyboard = [
            [InlineKeyboardButton("💳 Monthly Subscription", callback_data="forex_monthly")],
            [InlineKeyboardButton("💳 Yearly Subscription", callback_data="forex_yearly")],
            [InlineKeyboardButton("⬅️ Back", callback_data="main_start"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

    if data == "forex_monthly":
        text = (
            "💳 *Monthly Subscription*\n\n"
            "👉 Price: $30 (#46,000)\n\n"
            "Choose payment method:"
        )
        keyboard = [
            [InlineKeyboardButton("Pay with Crypto", callback_data="forex_monthly_crypto")],
            [InlineKeyboardButton("Pay with Bank Transfer", callback_data="forex_monthly_bank")],
            [InlineKeyboardButton("⬅️ Back", callback_data="forex_signals"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

    if data == "forex_monthly_crypto":
        text = (
            "💰 *Pay with Crypto*\n\n"
            "Send *30 USDT (TRC20)* to:\n"
            "`TBKywoaCNWG9f5RexGCDV3dEMRrDFgBEfS`\n\n"
            "⚠️ Make sure network = TRC20.\n"
            "⚠️ Wrong payments = loss of funds.\n\n"
            "After payment, send screenshot to admin 👇"
        )
        keyboard = [
            [InlineKeyboardButton("Confirm Payment", url="https://t.me/Hon_joshuaa")],
            [InlineKeyboardButton("⬅️ Back", callback_data="forex_monthly"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

    if data == "forex_monthly_bank":
        text = (
            "🏦 *Pay with Bank Transfer*\n\n"
            "Transfer *#46,000* to:\n\n"
            "Account: `0928356346`\n"
            "Bank: PAGA\n"
            "Name: Honour Afangideh\n\n"
            "After payment, send screenshot to admin 👇"
        )
        keyboard = [
            [InlineKeyboardButton("Confirm Payment", url="https://t.me/Hon_joshuaa")],
            [InlineKeyboardButton("⬅️ Back", callback_data="forex_monthly"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

    if data == "forex_yearly":
        text = (
            "💳 *Yearly Subscription*\n\n"
            "👉 Price: $300 (#460,000)\n\n"
            "Choose payment method:"
        )
        keyboard = [
            [InlineKeyboardButton("Pay with Crypto", callback_data="forex_yearly_crypto")],
            [InlineKeyboardButton("Pay with Bank Transfer", callback_data="forex_yearly_bank")],
            [InlineKeyboardButton("⬅️ Back", callback_data="forex_signals"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

    if data == "forex_yearly_crypto":
        text = (
            "💰 *Pay with Crypto*\n\n"
            "Send *300 USDT (TRC20)* to:\n"
            "`TBKywoaCNWG9f5RexGCDV3dEMRrDFgBEfS`\n\n"
            "⚠️ Make sure network = TRC20.\n"
            "⚠️ Wrong payments = loss of funds.\n\n"
            "After payment, send screenshot to admin 👇"
        )
        keyboard = [
            [InlineKeyboardButton("Confirm Payment", url="https://t.me/Hon_joshuaa")],
            [InlineKeyboardButton("⬅️ Back", callback_data="forex_yearly"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

    if data == "forex_yearly_bank":
        text = (
            "🏦 *Pay with Bank Transfer*\n\n"
            "Transfer *#460,000* to:\n\n"
            "Account: `0928356346`\n"
            "Bank: PAGA\n"
            "Name: Honour Afangideh\n\n"
            "After payment, send screenshot to admin 👇"
        )
        keyboard = [
            [InlineKeyboardButton("Confirm Payment", url="https://t.me/Hon_joshuaa")],
            [InlineKeyboardButton("⬅️ Back", callback_data="forex_yearly"),
             InlineKeyboardButton("🏠 Menu", callback_data="main_start")]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

    # --- COMING SOON ---
    if data == "coming_soon":
        await query.answer("❌ This option is not available yet.", show_alert=True)
        return

# --- MAIN APP ---
def main():
    app = Application.builder().token("8118639742:AAF3HyXR4WZ06ltncdvWzx3yXzYpvmeHg1A").build()
    app.add_handler(CommandHandler("start", entry))
    app.add_handler(CallbackQueryHandler(button_handler))
    print("🤖 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()

