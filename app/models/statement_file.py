from sqlalchemy import (Column,Integer,String,DateTime,ForeignKey)
from datetime import datetime
from app.database.db import Base


class StatementFile(Base):
    __tablename__ = "statement_files"
    id = Column(Integer,primary_key=True,index=True)
    user_id = Column(Integer,ForeignKey("user.id"),nullable=False)
    original_filename = Column(String,nullable=False)
    stored_filename = Column(String,nullable=False)
    file_path = Column(String,nullable=False)
    file_hash = Column(String,nullable=False,unique=True)
    file_size = Column(Integer,nullable=False)
    status = Column(String,default="UPLOADED")
    uploaded_at = Column(DateTime,default=datetime.utcnow)