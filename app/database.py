from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "postgresql://postgres:life123@localhost/fastapi"


engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# talks to our database
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# while True:

#   try:
#     conn = psycopg2.connect(host='localhost', database ='fastapi', user='postgres', password='life123', cursor_factory=RealDictCursor)
#     cursor = conn.cursor()
#     print("database connection is successful")
#     break
#   except Exception as error:
#     print("connecting to database failed")
#     print("error:", error)
#     time.sleep(3)
