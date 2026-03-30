from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

DB_USER = "inventory_admin"
DB_PASSWORD = "Testing%40345"
db_url = f"postgresql://{DB_USER}:{DB_PASSWORD}@localhost:5432/inventory_db"
engine = create_engine(db_url)

session = sessionmaker(autocommit=False, autoflush=False, bind=engine)