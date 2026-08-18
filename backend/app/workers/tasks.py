from app.workers.celery_app import celery_app


@celery_app.task(name='scrape.process_upload')
def process_upload(upload_id: str):
    return {'upload_id': upload_id, 'status': 'processed'}
