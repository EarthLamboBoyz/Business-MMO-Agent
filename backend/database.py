import os
from qdrant_client import QdrantClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Configuration
# Using localhost because we are running outside the container (on the host)
# interacting with ports mapped in docker-compose.
QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT = int(os.getenv("QDRANT_PORT", 6333))

POSTGRES_USER = os.getenv("POSTGRES_USER", "ceo")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "password")
POSTGRES_DB = os.getenv("POSTGRES_DB", "business_mmo")
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = int(os.getenv("POSTGRES_PORT", 5540)) # Updated port

# Qdrant Connection
_qdrant_client = None

def get_qdrant_client() -> QdrantClient:
    global _qdrant_client
    if _qdrant_client is None:
        try:
            _qdrant_client = QdrantClient(host=QDRANT_HOST, port=QDRANT_PORT)
             # Simple check to verify connection
            _qdrant_client.get_collections()
            print(f"✅ Connected to Qdrant at {QDRANT_HOST}:{QDRANT_PORT}")
        except Exception as e:
            print(f"❌ Failed to connect to Qdrant: {e}")
            raise e
    return _qdrant_client

# Postgres Connection
DATABASE_URL = f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def check_postgres_connection():
    try:
        with engine.connect() as connection:
            print(f"✅ Connected to Postgres at {POSTGRES_HOST}:{POSTGRES_PORT}")
    except Exception as e:
        print(f"❌ Failed to connect to Postgres: {e}")
        raise e
