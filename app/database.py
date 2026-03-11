import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

load_dotenv()

DB_SERVER = os.getenv("MSSQL_SERVER")
DB_NAME = os.getenv("MSSQL_DATABASE")
DB_USER = os.getenv("MSSQL_USERNAME")
DB_PASSWORD = os.getenv("MSSQL_PASSWORD")

connection_string = f"mssql+pyodbc://{DB_USER}:{DB_PASSWORD}@{DB_SERVER}/{DB_NAME}?driver=ODBC+Driver+17+for+SQL+Server"

engine = create_engine(connection_string, echo=False, fast_executemany=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
