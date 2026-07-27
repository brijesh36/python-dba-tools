import logging
import os
import sys

from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from python_dba_tools.db.sqlserver import close_connection, connect, execute_query

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


def main() -> None:
    conn = None
    try:
        conn = connect()
        query = """
        SELECT
            @@SERVERNAME AS ServerName,
            @@VERSION AS Version,
            DB_NAME() AS DatabaseName,
            GETDATE() AS CurrentTime
        """
        rows = execute_query(conn, query)
        for row in rows:
            logger.info("Server: %s", row[0])
            logger.info("Version: %s", row[1])
            logger.info("Database: %s", row[2])
            logger.info("Current Time: %s", row[3])
    except Exception as exc:
        logger.exception("Connection failed: %s", exc)
    finally:
        close_connection(conn)


if __name__ == "__main__":
    main()
