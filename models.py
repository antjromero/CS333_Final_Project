from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Task(db.Model):
    __tablename__ = "tasks"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(100),
        nullable=False
    )

    priority = db.Column(
        db.String(20),
        nullable=False
    )

    completed = db.Column(
        db.Boolean,
        default=False
    )

    def __repr__(self):
        return (
            f"Task(id={self.id}, "
            f"title='{self.title}', "
            f"priority='{self.priority}', "
            f"completed={self.completed})"
        )