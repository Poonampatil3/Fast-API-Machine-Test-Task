import os
from urllib.parse import quote_plus

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


def _get_database_url() -> str:
	database_url = os.getenv("DATABASE_URL")
	if database_url:
		if not database_url.startswith("mysql+pymysql://"):
			raise RuntimeError(
				"DATABASE_URL must start with 'mysql+pymysql://'. This project is configured for MySQL only."
			)
		return database_url

	db_user = os.getenv("DB_USER", "fastapi_user")
	db_password = os.getenv("DB_PASSWORD", "Poonam@123")
	db_host = os.getenv("DB_HOST", "localhost")
	db_port = os.getenv("DB_PORT", "3306")
	db_name = os.getenv("DB_NAME", "fastapi_db")

	encoded_password = quote_plus(db_password)
	return f"mysql+pymysql://{db_user}:{encoded_password}@{db_host}:{db_port}/{db_name}"


DATABASE_URL = _get_database_url()

engine = create_engine(
	DATABASE_URL,
	pool_pre_ping=True,
	pool_recycle=3600,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()