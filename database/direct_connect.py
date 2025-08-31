import asyncio
import asyncpg
import urllib.parse

# Your database connection string.
DATABASE_URL = os.getenv("DATABASE_URL")

async def main():
    """
    Connects directly to the PostgreSQL database using asyncpg and runs a test query.
    """
    conn = None
    print("Attempting a direct connection using asyncpg...")
    try:
        # asyncpg.connect() can take the connection URI directly.
        conn = await asyncpg.connect(DATABASE_URL)
        print("\n[SUCCESS] Connection established successfully!")

        # fetchval is a simple way to get a single value from a query.
        result = await conn.fetchval("SELECT 1")

        if result == 1:
            print(f"Test query 'SELECT 1' returned: {result}. The database is responsive.")
        else:
            print(f"[WARNING] Query returned an unexpected value: {result}")

    except asyncpg.exceptions.InvalidPasswordError:
        print("\n[ERROR] Authentication failed. Please check your username and password.")
    except OSError as e:
        print(f"\n[ERROR] A network error occurred. Could not connect to the database.")
        print(f"DETAILS: {e}")
        print("Please check the host address and ensure it is reachable from your network.")
    except Exception as e:
        print(f"\n[ERROR] An unexpected error occurred: {e}")
    finally:
        if conn:
            # Ensure the connection is always closed.
            await conn.close()
            print("\nConnection closed.")


if __name__ == "__main__":
    # Ensure you have the library installed: pip install asyncpg
    try:
        asyncio.run(main())
    except ImportError:
        print("[ERROR] The 'asyncpg' library is not installed. Please run: pip install asyncpg")
