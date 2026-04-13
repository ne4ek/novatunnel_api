from app.db.create_pool import connection_pool, create_pool
from app.db.repositories.user_repository import UserRepository
from app.db.repositories.session_repository import SessionRepository
from app.db.repository_provider import RepositoryProvider




repository_provider = RepositoryProvider(
    user_repository=UserRepository(connection_pool),
    session_repository=SessionRepository(connection_pool)
    )