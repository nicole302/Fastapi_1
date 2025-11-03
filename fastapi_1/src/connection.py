from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()
user = os.getenv("USER")
host = os.getenv("HOST")
password = os.getenv("PASSWORD")
db = os.getenv("DATABASE")
port = os.getenv("PORTA")
DATABASE_URL = f"postgresql://{user}:{password}@{host}:{port}/{db}"
engine = create_engine(
    DATABASE_URL,
)

session = sessionmaker(autocommit=False, bind=engine)
Base = declarative_base()

def teste_connection():
    try:
        conn = engine.connect()
        print("Conexão bem-sucedida!")
     
    except Exception as e:
        print("Erro ao conectar ao banco de dados:", str(e))

if __name__ == "__main__":
    teste_connection()        