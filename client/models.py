import datetime

from sqlalchemy import Integer, Column, String, Float
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    id = Column(Integer, primary_key=True, index=True)


class Ticker(Base):
    __tablename__ = 'tickers'

    name = Column(String)
    price = Column(Float)
    time = Column(Integer, default=datetime.datetime.now().timestamp())
