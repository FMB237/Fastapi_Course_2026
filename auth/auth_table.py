from sqlalchemy import text

import auth_model
from auth_database import Base, engine


def create_tables() -> None:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    Base.metadata.create_all(bind=engine)
    print("Tables created successfully.")


if __name__ == "__main__":
    create_tables()
