from asyncpg.pool import Pool
from app.db.db_open_and_close_connection import open_and_close_connection
from app.dto.session import Session

class SessionRepository:
    def __init__(self, db_connection_pool: Pool):
        self.db_connection_pool = db_connection_pool

    @open_and_close_connection
    async def create_session(self, session: Session, connection=None) -> str:
        query = """
            INSERT INTO sessions (user_id, uuid, created_at, is_active, device) 
            VALUES ($1, $2, $3, $4, $5) 
            RETURNING uuid
        """
        return await connection.fetchval(
            query, session.user_id, session.uuid, session.created_at, session.is_active, session.device
        )

    @open_and_close_connection
    async def get_session_by_uuid(self, uuid: str, connection=None) -> Session | None:
        query = "SELECT * FROM sessions WHERE uuid = $1"
        return self.get_session_from_row(await connection.fetchrow(query, uuid))

    @open_and_close_connection
    async def get_sessions_by_user_id(self, user_id: int, connection=None) -> list[Session]:
        query = "SELECT * FROM sessions WHERE user_id = $1"
        rows = await connection.fetch(query, user_id)
        return [self.get_session_from_row(row) for row in rows]

    @open_and_close_connection
    async def update_session(self, new_session: Session, connection=None) -> bool:
        query = """
            UPDATE sessions 
            SET created_at = $1, is_active = $2, device = $3
            WHERE uuid = $4
        """
        result = await connection.execute(
            query, new_session.created_at, new_session.is_active, new_session.device, new_session.uuid
        )
        return result == 'UPDATE 1'

    @open_and_close_connection
    async def delete_session(self, uuid: str, connection=None) -> bool:
        query = "DELETE FROM sessions WHERE uuid = $1"
        result = await connection.execute(query, uuid)
        return result == 'DELETE 1'

    @open_and_close_connection
    async def delete_sessions_by_user_id(self, user_id: int, connection=None) -> int:
        query = "DELETE FROM sessions WHERE user_id = $1"
        result = await connection.execute(query, user_id)
        return int(result.split()[1])  # Extracts the number of rows deleted

    def get_session_from_row(self, row):
        if row is None:
            return None
        return Session(
            user_id=row['user_id'],
            uuid=row['uuid'],
            created_at=row['created_at'],
            is_active=row['is_active'],
            device=row['device']
        )