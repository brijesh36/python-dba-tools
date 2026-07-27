# python-dba-tools

Production-style Python utilities for SQL Server administration and DBA tasks.

## Structure

- config/ - runtime configuration files
- scripts/ - runnable entrypoint scripts
- src/python_dba_tools/ - reusable Python package code
- logs/ - application logs

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Update the connection settings in config/config.ini.
3. Run the SQL Server health check:
   ```bash
   python scripts/run_sqlserver_check.py
   ```

## Dependencies

- pyodbc
