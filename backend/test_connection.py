import sys

print("\n--- Testing Connections ---")

# Test Qdrant
try:
    from database import get_qdrant_client
    print("Testing Qdrant (The Brain)...")
    get_qdrant_client()
except ImportError:
    print("⚠️ Qdrant library not installed.")
except Exception as e:
    print(f"❌ Qdrant Test Failed: {e}")

# Test Postgres
try:
    # Try importing psycopg2 to see if it exists
    import psycopg2
    from database import check_postgres_connection
    print("Testing Postgres (The Memory)...")
    check_postgres_connection()
except ImportError:
    print("⚠️ MySQL/Postgres driver (psycopg2) not installed. Postgres connection skipped.")
except Exception as e:
    print(f"❌ Postgres Test Failed: {e}")

print("\n-------------------------")
