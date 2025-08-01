from apscheduler.schedulers.blocking import BlockingScheduler
from delta_pipeline import append_data
from email_utils import send_email

scheduler = BlockingScheduler()

@scheduler.scheduled_job('interval', minutes=5)
def run_job():
    data, timestamp = append_data()
    html = data.to_html(index=False)
    subject = f"New Delta Data - {timestamp}"
    send_email(subject, html, "recipient@example.com")

print("Scheduler started. Runs every 5 minutes.")
scheduler.start()
