import asyncio
from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.exc import SQLAlchemyError

# --- Database Configuration ---
# Your database connection string.
# IMPORTANT: The dialect is changed from "postgres" to "postgresql+asyncpg"
# to ensure SQLAlchemy uses the correct asynchronous driver.
# The "?sslmode=require" parameter has been removed as it's not supported by asyncpg in the URL.
DATABASE_URL = os.getenv("DATABASE_URL")

# --- SQLAlchemy Engine and Session Setup ---
try:
    # Create the asynchronous engine for database operations.
    engine = create_async_engine(
        DATABASE_URL,
        echo=False,  # Set to True to see generated SQL queries
    )

    # Create a configured "session maker" to generate new session objects.
    async_session = async_sessionmaker(
        bind=engine,
        expire_on_commit=False,
        class_=AsyncSession
    )
except ImportError:
    print("[ERROR] SQLAlchemy is not installed. Please run: pip install SQLAlchemy")
    engine = None
    async_session = None
except Exception as e:
    print(f"[ERROR] Failed to initialize SQLAlchemy engine: {e}")
    engine = None
    async_session = None


# --- Connection Test Function ---
async def test_sqlalchemy_connection():
    """
    Establishes a connection to the database using SQLAlchemy and executes
    a simple query to verify that the connection is working correctly.
    """
    if not async_session:
        print("[INFO] Cannot run test because the database session is not configured.")
        return

    print("Attempting to connect to the database via SQLAlchemy...")
    try:
        # Get a new session from the session maker
        async with async_session() as session:
            # The 'begin' block ensures the transaction is properly handled
            async with session.begin():
                # Execute a simple test query using the text() construct for security.
                result = await session.execute(text("SELECT 1"))
                scalar_result = result.scalar_one_or_none()

                if scalar_result == 1:
                    print("\n[SUCCESS] SQLAlchemy connection is working correctly!")
                    print(f"Test query 'SELECT 1' returned: {scalar_result}")
                else:
                    print("\n[WARNING] Connection successful, but query returned an unexpected result.")

    except (SQLAlchemyError, OSError) as e:
        print(f"\n[ERROR] An error occurred while connecting to the database.")
        print(f"DETAILS: {e}")
        print("\n--- Troubleshooting ---")
        print("1. Ensure 'SQLAlchemy' and 'asyncpg' are installed (`pip install SQLAlchemy asyncpg`).")
        print("2. Verify that the database credentials and address in DATABASE_URL are correct.")
    except Exception as e:
        print(f"\n[ERROR] An unexpected error occurred: {e}")


# --- Main Execution Block ---
if __name__ == "__main__":
    # Run the asynchronous connection test
    asyncio.run(test_sqlalchemy_connection())

