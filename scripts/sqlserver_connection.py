import configparser
import logging
import os

import pyodbc

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

CONFIG_PATH = os.path.join(os.path.dirname(__file__), "config.ini")


def load_config() -> configparser.SectionProxy:
    config = configparser.ConfigParser()
    if not os.path.exists(CONFIG_PATH):
        raise FileNotFoundError(f"Configuration file not found: {CONFIG_PATH}")

    config.read(CONFIG_PATH)
    if "sqlserver" not in config:
        raise KeyError("Missing [sqlserver] section in config.ini")

    return config["sqlserver"]


def normalize_value(value: str) -> str:
    return value.strip().strip('"').strip("'")


def build_connection_string(cfg: configparser.SectionProxy) -> str:
    server = normalize_value(cfg.get('server', 'localhost'))
    database = normalize_value(cfg.get('database', 'master'))
    username = normalize_value(cfg.get('username', ''))
    password = normalize_value(cfg.get('password', ''))
    driver = normalize_value(cfg.get('driver', '{ODBC Driver 18 for SQL Server}'))

    return (
        f"DRIVER={driver};"
        f"SERVER={server};"
        f"DATABASE={database};"
        f"UID={username};"
        f"PWD={password};"
        "Encrypt=yes;"
        "TrustServerCertificate=yes;"
        "Connect Timeout=10;"
    )


def connect() -> pyodbc.Connection:
    cfg = load_config()
    conn_str = build_connection_string(cfg)
    return pyodbc.connect(conn_str)


def execute_query(conn: pyodbc.Connection) -> None:
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT
            @@SERVERNAME AS ServerName,
            @@VERSION AS Version,
            DB_NAME() AS DatabaseName,
            GETDATE() AS CurrentTime
        """
    )
    row = cursor.fetchone()

    if row:
        logger.info("Connected successfully")
        logger.info("Server: %s", row[0])
        logger.info("Version: %s", row[1])
        logger.info("Database: %s", row[2])
        logger.info("Current Time: %s", row[3])
    else:
        logger.warning("No data returned from query")

    cursor.close()


def close_connection(conn: pyodbc.Connection) -> None:
    if conn:
        conn.close()


def main() -> None:
    conn = None
    try:
        conn = connect()
        execute_query(conn)
    except (FileNotFoundError, KeyError, pyodbc.Error) as exc:
        logger.exception("Connection failed: %s", exc)
    finally:
        if conn is not None:
            close_connection(conn)


if __name__ == "__main__":
    main()
