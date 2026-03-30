

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-8418662570bd44f99e7de6f7391acf0c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ4NjM1MDcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQzZTFiLWJmMDEtNzdmNi1iMzM2LTRlNGU3NzE2MTcxYiJdfSwicnciOnsibnMiOlsiMDE5ZDNlMWItYmYwMS03N2Y2LWIzMzYtNGU0ZTc3MTYxNzFiIl19fSwicmlkIjoiMWI0NzYyMTktZGQ1ZS00NzBhLTk3NjItMDA5MWRmNGFiY2VjIn0.kkowKn11xsfsfxeJNSf-hr-tKyH5kJ0C7jn4h08fWNhpre3_U-70OFrmimFyciU0Zyst5pYlQd7M_SarMnYeDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

