from asyncpg.pool import Pool
from app.db.db_open_and_close_connection import open_and_close_connection

class DbInitTables:
    def __init__(self, db_connection_pool: Pool):
        self.db_connection_pool = db_connection_pool

    @open_and_close_connection
    async def init_db(self, connection=None):
        # Create tables if they do not exist
        await connection.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INNEGER NOT NULL,
                username TEXT,
                first_name TEXT,
                last_name TEXT,
                auth_date REAL NOT NULL,
            )
        ''')

        await connection.execute('''
            CREATE TABLE IF NOT EXISTS sessions (
                user_id FOREIGN KEY REFERENCES users(id),
                uuid TEXT NOT NULL,
                created_at REAL NOT NULL,
                is_active BOOLEAN NOT NULL DEFAULT TRUE,
                device TEXT DEFAUL NULL,
            )
        ''')

        await connection.execute('''
            CREATE TABLE IF NOT EXISTS servers (
        ''')