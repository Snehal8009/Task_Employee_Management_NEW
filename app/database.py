
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.config import settings


engine = create_engine(# create sql ALchemy engine
    settings.DATABASE_URL,# provide the mysql connection url
    pool_pre_ping =True# check if connection is alive before using it=True
)

SessionLocal = sessionmaker(
    autocommit=False, #Changes are not automatically committed to the database.
    autoflush=False, #Changes are not automatically flushed before every query.
    bind=engine #Connects sessions to our database engine.
)

Base = declarative_base()

#defines a function that provides a database session.
def get_db():
    db = SessionLocal() #creates a new session.

    try:
        yield db #provides that session to the API endpoint or another dependency.
    finally:#finally: ensures cleanup happens after the request finishes.
        db.close()
