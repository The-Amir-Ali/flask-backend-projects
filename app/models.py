from sqlalchemy.orm import Mapped, mapped_column
from app.extensions import db

class file(db.Model):
    __table_name__ = 'files'

    id: Mapped[int] = mapped_column(primary_key=True)
    file_name: Mapped[str] = mapped_column(nullable=False)
    file_path: Mapped[str] = mapped_column(nullable=False)