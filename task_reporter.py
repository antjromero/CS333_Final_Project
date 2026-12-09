from viewer import Viewer


class TaskReporter:

    @staticmethod
    def get_total_tasks():
        tasks = Viewer.get_all_tasks()
        return len(tasks)

    @staticmethod
    def get_completed_tasks():
        tasks = Viewer.get_all_tasks()

        count = 0

        for task in tasks:
            if task.completed:
                count += 1

        return count

    @staticmethod
    def get_incomplete_tasks():
        tasks = Viewer.get_all_tasks()

        count = 0

        for task in tasks:
            if not task.completed:
                count += 1

        return count

    @staticmethod
    def get_completion_rate():
        total = TaskReporter.get_total_tasks()

        if total == 0:
            return 0

        completed = TaskReporter.get_completed_tasks()

        return round((completed / total) * 100, 2)

    @staticmethod
    def get_priority_count(priority):
        tasks = Viewer.get_all_tasks()

        count = 0

        for task in tasks:
            if task.priority == priority:
                count += 1

        return count

    @staticmethod
    def get_report():
        return {
            "total_tasks": TaskReporter.get_total_tasks(),
            "completed_tasks": TaskReporter.get_completed_tasks(),
            "incomplete_tasks": TaskReporter.get_incomplete_tasks(),
            "completion_rate": TaskReporter.get_completion_rate(),
            "high_priority": TaskReporter.get_priority_count("High"),
            "medium_priority": TaskReporter.get_priority_count("Medium"),
            "low_priority": TaskReporter.get_priority_count("Low")
        }