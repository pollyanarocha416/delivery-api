from sqlalchemy import create_engine
from settings import database_url

db = create_engine(database_url)
