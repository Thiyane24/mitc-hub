import sys
from pathlib import Path

from sqlalchemy import create_engine

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.core.config import get_settings


def main() -> None:
    schema = Path(__file__).resolve().parents[1] / "schema.sql"
    engine = create_engine(get_settings().database_url, pool_pre_ping=True)
    with engine.begin() as connection:
        raw = connection.connection.driver_connection
        with raw.cursor() as cursor:
            cursor.execute(schema.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
