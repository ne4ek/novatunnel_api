from app.db.repositories.user_repository import UserRepository
from app.db.repositories.session_repository import SessionRepository

class RepositoryProvider:
    def __init__(
            self, user_repository: UserRepository, 
            session_repository: SessionRepository
                 ):
        self.user_repository = user_repository
        self.session_repository = session_repository

    async def get_user_repository(self):
        return self.user_repository
    
    async def get_session_repository(self):
        return self.session_repository