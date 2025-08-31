import asyncio
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

# Import the async_session from your existing database.py file
from database import async_session

async def check_database_connection():
    """
    Uses the configured async_session to connect to the database
    and execute a simple query to verify the connection.
    """
    if not async_session:
        print("[ERROR] async_session is not configured in database.py.")
        return

    print("Attempting to connect to the database using the configured session...")
    try:
        # Get a session from the sessionmaker
        async with async_session() as session:
            # Execute a simple query
            result = await session.execute(text("SELECT 1"))
            scalar_result = result.scalar_one_or_none()

            if scalar_result == 1:
                print("\n[SUCCESS] Database connection verified successfully!")
                print(f"Test query 'SELECT 1' returned: {scalar_result}")
            else:
                print("\n[WARNING] Connection was successful, but the test query returned an unexpected result.")

    except (SQLAlchemyError, OSError) as e:
        print(f"\n[ERROR] An error occurred while trying to connect to the database.")
        print(f"DETAILS: {e}")
        print("\n--- Troubleshooting ---")
        print("1. Ensure the database server is running and accessible.")
        print("2. Double-check the DATABASE_URL in your 'database.py' file.")
        print("3. Verify that your network/firewall settings allow the connection.")
    except Exception as e:
        print(f"\n[ERROR] An unexpected error occurred: {e}")

if __name__ == "__main__":
    # Run the asynchronous test function
    asyncio.run(check_database_connection())
