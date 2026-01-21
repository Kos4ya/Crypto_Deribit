from celery import Celery
from celery.schedules import crontab
import os

app = Celery('app')

# Используем переменные окружения из Docker
REDIS_URL = os.getenv('REDIS_URL', 'redis://redis:6379/0')
CELERY_BROKER_URL = os.getenv('CELERY_BROKER_URL', 'redis://redis:6379/0')

app.conf.update(
    broker_url=CELERY_BROKER_URL,
    result_backend=os.getenv('CELERY_RESULT_BACKEND', 'redis://redis:6379/1'),

    beat_schedule={
        'collect-btc-data-every-minute': {
            'task': 'client.tasks.collect_index_data',
            'schedule': crontab(minute='*/1'),  # Каждую минуту
            'args': ('btc_usd',),
        },
        'collect-eth-data-every-minute': {
            'task': 'client.tasks.collect_index_data',
            'schedule': crontab(minute='*/1'),
            'args': ('eth_usd',),
        },
    },

    task_serializer='json',
    result_serializer='json',
    accept_content=['json'],
    timezone='UTC',
    enable_utc=True,
    broker_connection_retry_on_startup=True,
)

# Автоматическая регистрация задач
app.autodiscover_tasks(['client'])