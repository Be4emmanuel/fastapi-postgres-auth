from sqlalchemy.orm import session

class baseRepository:
    def __init__(self, session: session) -> None:
        self.session = session 