from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
db_url="postgresql://postgres:postgres123@localhost:5432/fastapitut"
engine=create_engine(db_url)
Sessionlocal= sessionmaker(autocommit=False, autoflush=False,bind=engine)