from dotenv import load_dotenv
import os

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"

DATABASE_URL = "mssql+pyodbc://@SRIKAR\\SRIKAR/fastapi_db?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"