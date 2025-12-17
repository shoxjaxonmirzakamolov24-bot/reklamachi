from database import get_next_ad, update_last_sent_position
from telegram import Bot

async def send_ad(context):
    bot = context.bot
    group_id = context.job.data

    next_ad = get_next_ad()

    if next_ad:
        ad_id, ad_type, content, caption, position = next_ad
        if ad_type == "text":
            await bot.send_message(chat_id=group_id, text=content)
        elif ad_type == "image":
            await bot.send_photo(chat_id=group_id, photo=content, caption=caption)

        update_last_sent_position(position)

def schedule_jobs(job_queue, group_id):
    job_queue.run_repeating(send_ad, interval=3600, first=10, data=group_id)

def pause_jobs(job_queue):
    job_queue.stop()

def resume_jobs(job_queue, group_id):
    job_queue.start()
    schedule_jobs(job_queue, group_id)