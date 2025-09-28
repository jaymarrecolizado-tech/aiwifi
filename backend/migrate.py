import os
import pymysql
from dotenv import load_dotenv


def main():
    env_path = os.path.join(os.path.dirname(__file__), '.env')
    if os.path.exists(env_path):
        load_dotenv(env_path)

    host = os.getenv('DB_HOST', 'localhost')
    port = int(os.getenv('DB_PORT', '3306'))
    user = os.getenv('DB_USER', 'root')
    password = os.getenv('DB_PASSWORD', '')
    dbname = os.getenv('DB_NAME', 'aiwifi')

    conn = pymysql.connect(host=host, port=port, user=user, password=password)
    conn.autocommit(True)
    cur = conn.cursor()
    cur.execute(f"CREATE DATABASE IF NOT EXISTS `{dbname}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
    cur.execute(f"USE `{dbname}`;")

    migration_file = os.path.join(os.path.dirname(__file__), 'migrations', '001_create_wifi_sites.sql')
    with open(migration_file, 'r', encoding='utf-8') as f:
        sql = f.read()
    for stmt in [s.strip() for s in sql.split(';') if s.strip()]:
        cur.execute(stmt)

    cur.close()
    conn.close()
    print('Migration applied successfully.')


if __name__ == '__main__':
    main()