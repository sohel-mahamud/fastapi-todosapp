from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base

# SQLALCHEMY_DATABASE_URL = (
#     "mysql+pymysql://root:Sohel%4012@127.0.0.1:3306/todoapplication"
# )

SQLALCHEMY_DATABASE_URL = "postgresql+psycopg2://postgres.mzqqykhyqgfgcgkqgsut:Sohelmahamud@aws-1-us-west-2.pooler.supabase.com:5432/postgres"

engine = create_engine(SQLALCHEMY_DATABASE_URL)


SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base = declarative_base()
