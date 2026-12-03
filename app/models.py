from app.extensions import my_db
from sqlalchemy.orm import Mapped, mapped_column

class User(my_db.Model):
    id: Mapped[int] = mapped_column(primary_key=True, nullable=False)
    username: Mapped[str] = mapped_column(unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)