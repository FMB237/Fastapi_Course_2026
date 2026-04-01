from sqlalchemy import inspect, text

import auth_model
from auth_database import Base, engine


def create_tables() -> None:
    with engine.begin() as connection:
        connection.execute(text("SELECT 1"))

    Base.metadata.create_all(bind=engine)
    print("Tables created successfully.")


def sync_auth_users_schema() -> None:
    inspector = inspect(engine)
    if "auth_users" not in inspector.get_table_names():
        create_tables()
        return

    columns = {column["name"] for column in inspector.get_columns("auth_users")}

    with engine.begin() as connection:
        if "password_hash" not in columns and "password" in columns:
            connection.execute(
                text("ALTER TABLE auth_users CHANGE password password_hash VARCHAR(255) NOT NULL")
            )
            columns.remove("password")
            columns.add("password_hash")

        if "password_hash" not in columns:
            connection.execute(
                text("ALTER TABLE auth_users ADD COLUMN password_hash VARCHAR(255) NOT NULL")
            )

        if "role" not in columns:
            connection.execute(
                text(
                    "ALTER TABLE auth_users ADD COLUMN role VARCHAR(50) NOT NULL DEFAULT 'user'"
                )
            )

        if "email" in columns:
            connection.execute(
                text("ALTER TABLE auth_users MODIFY email VARCHAR(255) NOT NULL")
            )

        if "username" in columns:
            connection.execute(
                text("ALTER TABLE auth_users MODIFY username VARCHAR(255) NOT NULL")
            )

    Base.metadata.create_all(bind=engine)
    print("auth_users schema synced successfully.")


if __name__ == "__main__":
    sync_auth_users_schema()
