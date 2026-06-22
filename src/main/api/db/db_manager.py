from sqlalchemy.orm import Session
from sqlalchemy import select
from src.main.api.db.models.account_table import Account
from src.main.api.db.models.user_table import User
from src.main.api.db.models.credit_table import Credit


class DbManager:
    def __init__(self, db_session: Session):
        self.db = db_session

    def get_user(self, username: str) -> User | None:
        return self.db.execute(select(User).filter_by(username=username)).scalars().first()

    def get_account(self, account_id: int) -> Account | None:
        self.db.expire_all()
        return self.db.execute(select(Account).filter_by(id=account_id)).scalars().first()

    def get_credit(self, credit_id: int) -> Credit | None:
        self.db.expire_all()
        return self.db.execute(select(Credit).filter_by(id=credit_id)).scalars().first()