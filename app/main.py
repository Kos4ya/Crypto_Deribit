from fastapi import FastAPI

app = FastAPI()


@app.get('/')
async def root():
    return {"message": "Insturction"}


@app.get('all')
async def get_all_by_coin(ticker: str = ''):
    pass


@app.get('last_price/')
async def get_last_price(ticker: str = ''):
    pass


@app.get('price_by_data/')
async def get_price_by_data(ticker: str = ''):
    pass



