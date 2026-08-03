from core.settings import Settings
from sqlmodel import Session, create_engine


class DatabaseConnection:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.engine = create_engine(settings.database_url, echo=False)

    def get_session(self):
        with Session(self.engine) as session:
            yield session
