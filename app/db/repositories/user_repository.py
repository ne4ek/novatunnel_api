from asyncpg.pool import Pool
from app.db.db_open_and_close_connection import open_and_close_connection
from app.dto.user import User


        # id INNEGER NOT NULL,
        # username TEXT,
        # first_name TEXT,
        # last_name TEXT,
        # auth_date REAL NOT NULL,

class UserRepository:
    def __init__(self, db_connection_pool: Pool):
        self.db_connection_pool = db_connection_pool

    @open_and_close_connection
    async def create_user(self, user: User, connection=None) -> int:
        query = "INSERT INTO users (id, username, first_name, last_name, auth_date) VALUES ($1, $2, $3, $4, $5) RETURNING id"
        return await connection.fetchval(query, user.id, user.username, user.first_name, user.last_name, user.auth_date)

    @open_and_close_connection
    async def get_user_by_id(self, user_id: int, connection=None) -> User | None:
        query = "SELECT * FROM users WHERE id = $1"
        return self.get_user_from_row(await connection.fetchrow(query, user_id))

    @open_and_close_connection
    async def update_user(self, new_user: User, connection=None) -> bool:
        query = "UPDATE users SET username = $1, first_name = $2, last_name = $3, auth_date = $4  WHERE id = $5"
        return bool(await connection.execute(query, new_user.username, new_user.first_name, new_user.last_name, new_user.auth_date, new_user.id))

    @open_and_close_connection
    async def delete_user(self, user_id, connection=None) -> bool:
        query = "DELETE FROM users WHERE id = $1"
        return await connection.execute(query, user_id)


    def get_user_from_row(self, row):
        if row is None:
            return None
        return User(id =row['id'],
                    username=row['username'],
                    first_name=row['first_name'],
                    last_name=row['last_name'],
                    auth_date=row['auth_date']
                    )