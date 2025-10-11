from apscheduler.schedulers.background import BackgroundScheduler
from pipeline import run_pipeline
from config import UPDATE_FREQUENCY

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(run_pipeline, 'interval', seconds=UPDATE_FREQUENCY)
    scheduler.start()
    return scheduler
