from telegram.ext import ConversationHandler, CommandHandler, MessageHandler, filters
from telegram import ReplyKeyboardRemove
import os
from database import add_ad, get_all_ads, delete_ad
from scheduler import pause_jobs, resume_jobs

ADMIN_ID = int(os.getenv("ADMIN_ID"))

# Add Advertisement Conversation Steps
ADDING_AD = range(1)

async def start(update, context):
    if update.effective_user.id != ADMIN_ID:
        return
    await update.message.reply_text("Welcome! Use /add, /list, /delete, /pause, or /resume to manage ads.")

async def add_ad_start(update, context):
    if update.effective_user.id != ADMIN_ID:
        return
    await update.message.reply_text("Send text or photo for the advertisement.")
    return ADDING_AD

async def add_ad_finish(update, context):
    if update.effective_user.id != ADMIN_ID:
        return

    if update.message.text:  # Text Advertisement
        content = update.message.text
        add_ad("text", content, None)
    elif update.message.photo:  # Image Advertisement
        photo = update.message.photo[-1].file_id
        caption = update.message.caption
        add_ad("image", photo, caption)
    else:
        await update.message.reply_text("Invalid advertisement format.")
        return ConversationHandler.END

    await update.message.reply_text("Advertisement added successfully.")
    return ConversationHandler.END

async def list_ads(update, context):
    if update.effective_user.id != ADMIN_ID:
        return

    ads = get_all_ads()
    if not ads:
        await update.message.reply_text("No advertisements found.")
        return
    
    response = "\n".join(
        [f"{ad[0]}. Type: {ad[1]}, Content: {ad[2][:30]}..." for ad in ads]
    )
    await update.message.reply_text(response)

async def delete_ad(update, context):
    if update.effective_user.id != ADMIN_ID:
        return

    if len(context.args) != 1:
        await update.message.reply_text("Usage: /delete <id>")
        return

    ad_id = int(context.args[0])
    delete_ad(ad_id)
    await update.message.reply_text(f"Advertisement {ad_id} deleted.")

async def pause_sending(update, context):
    if update.effective_user.id != ADMIN_ID:
        return
    pause_jobs(context.job_queue)
    await update.message.reply_text("Scheduled sending paused.")

async def resume_sending(update, context):
    if update.effective_user.id != ADMIN_ID:
        return
    GROUP_ID = int(os.getenv("GROUP_ID"))
    resume_jobs(context.job_queue, GROUP_ID)
    await update.message.reply_text("Scheduled sending resumed.")