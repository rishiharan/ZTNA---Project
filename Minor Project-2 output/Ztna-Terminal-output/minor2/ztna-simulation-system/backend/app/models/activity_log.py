from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime
from backend.app import db

class ActivityLog(db.Model):
    __tablename__ = 'activity_log'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, nullable=False)
    action = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<ActivityLog(id={self.id}, user_id={self.user_id}, action='{self.action}', timestamp='{self.timestamp}')>"