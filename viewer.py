from models import db, Task


class Viewer:

    @staticmethod
    def get_all_tasks():
        return Task.query.all()

    @staticmethod
    def get_task(task_id):
        return Task.query.get_or_404(task_id)

    @staticmethod
    def add_task(title, priority):
        task = Task(
            title=title,
            priority=priority
        )

        db.session.add(task)
        db.session.commit()

    @staticmethod
    def delete_task(task_id):
        task = Task.query.get_or_404(task_id)

        db.session.delete(task)
        db.session.commit()

    @staticmethod
    def complete_task(task_id):
        task = Task.query.get_or_404(task_id)

        task.completed = True

        db.session.commit()

    @staticmethod
    def update_priority(task_id, priority):
        task = Task.query.get_or_404(task_id)

        task.priority = priority

        db.session.commit()