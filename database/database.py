from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from sqlalchemy.exc import SQLAlchemyError

# Replace with your actual Aiven PostgreSQL URI.
# IMPORTANT:
# 1. The dialect is 'postgresql+asyncpg' to use the correct async driver.
# 2. The "?sslmode=require" parameter has been removed as it's not a valid
#    parameter for the asyncpg driver in the URL. SSL is handled automatically.
DATABASE_URL = os.getenv("DATABASE_URL")
# Create Async Engine
# The 'future=True' argument is deprecated as it's the default in modern SQLAlchemy.
engine = create_async_engine(
    DATABASE_URL,
    echo=True,  # Set to True for SQL logging, False for production
)

# Async sessionmaker factory
# This is the recommended way to create sessions.
async_session = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
    class_=AsyncSession
)

# Base class for your declarative models
Base = declarative_base()

# Dependency for FastAPI to get a DB session
# This is a more modern and simplified pattern for handling sessions.
async def get_db_session():
    """
    FastAPI dependency that provides a SQLAlchemy session.
    Ensures the session is always closed, and transactions are rolled back on error.
    """
    async with async_session() as session:
        try:
            yield session
            await session.commit()
        except SQLAlchemyError:
            await session.rollback()
            raise

