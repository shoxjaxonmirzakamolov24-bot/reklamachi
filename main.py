import os
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from admin_handlers import start, add_ad, list_ads, delete_ad, pause_sending, resume_sending
from scheduler import schedule_jobs, pause_jobs, resume_jobs
from database import init_db

async def error_handler(update, context):
    """Log and handle errors."""
    print(f"Update {update} caused error {context.error}")

def main():
    # Load environment variables
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    ADMIN_ID = int(os.getenv("ADMIN_ID"))
    GROUP_ID = int(os.getenv("GROUP_ID"))

    if not all([BOT_TOKEN, ADMIN_ID, GROUP_ID]):
        raise EnvironmentError("Missing BOT_TOKEN, ADMIN_ID, or GROUP_ID environment variables.")

    # Initialize database
    init_db()

    # Setup bot application
    application = Application.builder().token(BOT_TOKEN).build()

    # Register handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("add", add_ad))
    application.add_handler(CommandHandler("list", list_ads))
    application.add_handler(CommandHandler("delete", delete_ad))
    application.add_handler(CommandHandler("pause", pause_sending))
    application.add_handler(CommandHandler("resume", resume_sending))

    # Error handler
    application.add_error_handler(error_handler)

    # Start the scheduler
    schedule_jobs(application.job_queue, GROUP_ID)

    # Run the bot
    application.run_polling()

if __name__ == "__main__":
    main()