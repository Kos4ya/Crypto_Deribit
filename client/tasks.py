import logging

from client.main import app
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from client.models import Ticker
from dotenv import load_dotenv
import requests

load_dotenv()
POSTGRES_URL = 'postgresql://user:password@postgres:5432/crypto_db'
engine = create_engine(POSTGRES_URL)

logger = logging.getLogger(__name__)


@app.task
def collect_index_data(index_name: str):
    url = f'https://test.deribit.com/api/v2/public/get_index_price?index_name={index_name}'
    response = requests.get(url)

    if response.status_code != 200:
        app.logger.error(f"Failed to fetch data for {index_name}: {response.status_code}")
        return f"Failed to fetch {index_name}"

    json_data = response.json()
    time = json_data.get('usIn')
    result_data = json_data.get('result', {})

    with Session(engine) as session:
        db_data = Ticker(
            name=index_name,
            price=result_data.get('index_price'),
            time=time
        )
        session.add(db_data)
        session.commit()

    return f'Data saved for {index_name}'
