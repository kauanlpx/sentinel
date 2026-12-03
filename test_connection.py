from sqlalchemy import text
from app.database.database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version()"))
        print("Conexão com PostgreSQL realizada!")
        print(result.scalar())

except Exception as error:
    print("Erro ao conectar com PostgreSQL:")
    print(error)