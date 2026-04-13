from fastapi import HTTPException

from app.dto.telegram_auth_data import TelegramAuthData
from app.dto.session_uuid import SessionUUID
from app.db.models import User, Server, Session
from sqlalchemy.future import select
from app.uttils import generate_vmess_url
from icecream import ic


class Router:
    def __init__(self, app, async_session):
        self.app = app
        self.async_session = async_session
        self.setup_routes()

    def setup_routes(self):
        @self.app.post("/addServer")
        async def add_server(host: str, port: int, name: str):
            async with self.async_session() as db_session:
                stmt = select(Server).where((Server.host == host) | (Server.name == name))
                result = await db_session.execute(stmt)
                existing = result.scalars().all()

                for server in existing:
                    if server.host == host:
                        raise HTTPException(
                            status_code=400,
                            detail="This host is already defined."
                        )
                    if server.name == name:
                        raise HTTPException(
                            status_code=400,
                            detail="This name is already defined."
                        )

                new_server = Server(host=host, port=port, name=name)
                db_session.add(new_server)
                await db_session.commit()
                await db_session.refresh(new_server)

                return {"message": "Server was added!"}

        

        @self.app.post("/startSession")
        async def start_session(auth_data: TelegramAuthData):
            stmt_user = select(User).where(User.id == auth_data.id)
            async with self.async_session() as db_session:
                result_user = await db_session.execute(stmt_user)
                user = result_user.scalar_one_or_none()

                if not user:
                    user = User(
                        id=auth_data.id,
                        username=auth_data.username,
                        first_name=auth_data.first_name,
                        last_name=auth_data.last_name,
                        auth_date=auth_data.auth_date,
                    )
                    db_session.add(user)
                    await db_session.commit()
                    await db_session.refresh(user)

                new_session = Session(
                    user_id=user.id,
                    created_at=auth_data.auth_date,
                    uuid=auth_data.uuid,
                    is_active=True,
                )
                db_session.add(new_session)
                await db_session.commit()
                await db_session.refresh(new_session)

                return {"message": "Session started successfully"}

        @self.app.post("/sessionStatus")
        async def session_status(request: SessionUUID):
            sessionUUID = request.sessionUUID
            if not sessionUUID:
                raise HTTPException(status_code=400, detail="SessionUUID is required")

            stmt = select(Session).where(Session.uuid == sessionUUID)
            async with self.async_session() as db_session:
                result = await db_session.execute(stmt)
                session = result.scalar_one_or_none()

                if not session:
                    return {"status": "unauthorized", "message": "Session not found"}
                if not session.is_active:
                    return {"status": "inactive", "message": "Session is inactive"}

                user_stmt = select(User).where(User.id == session.user_id)
                result_user = await db_session.execute(user_stmt)
                user = result_user.scalar_one_or_none()

                return {
                    "status": "authorized",
                    "message": "Session is active",
                    "user": {
                        "id": user.id,
                        "username": user.username,
                        "first_name": user.first_name,
                        "last_name": user.last_name,
                    } if user else None,
                }


        @self.app.post('/getUrlsBySessionUUID')
        async def get_urls_by_session_uuid(request: SessionUUID):
            sessionUUID = request.sessionUUID
            if not sessionUUID:
                raise HTTPException(status_code=400, detail="SessionUUID is required")

            stmt_session = select(Session).where(Session.uuid == sessionUUID)
            async with self.async_session() as db_session:
                result_session = await db_session.execute(stmt_session)
                session_obj = result_session.scalar_one_or_none()
                
                if not session_obj:
                    raise HTTPException(status_code=404, detail="Session not found")
                elif not session_obj.is_active:
                    raise HTTPException(status_code=403, detail="Session is not active")

                stmt_server = select(Server)
                result_server = await db_session.execute(stmt_server)
                servers = result_server.scalars().all()

                urls = [
                    {
                        "url": generate_vmess_url(
                            uuid=sessionUUID,
                            host=server.host,
                            port=server.port,
                            name=server.name,
                        )
                    }
                    for server in servers
                ]

                return {"message": "success", "urls": urls}

        @self.app.get("/")
        def root():
            return {"message": "Welcome to the novatunnel API!"}
