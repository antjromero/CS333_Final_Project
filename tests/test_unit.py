from unittest.mock import MagicMock, patch
from models import Task
from viewer import Viewer
from task_reporter import TaskReporter
from app import app


# def test_create_task():

#     task = Task(
#         title="Homework",
#         priority="High"
#     )

#     assert task.title == "Homework"
#     assert task.priority == "High"




@patch("viewer.db.session")
@patch("viewer.Task")
def test_add_task(mock_task, mock_session):

    Viewer.add_task(
        "Homework",
        "High"
    )

    mock_task.assert_called_once_with(
        title="Homework",
        priority="High"
    )

    mock_session.add.assert_called_once()
    mock_session.commit.assert_called_once()


@patch("viewer.db.session")
@patch("viewer.Task")
def test_delete_task(mock_task, mock_session):

    fake_task = MagicMock()

    mock_task.query.get_or_404.return_value = fake_task

    Viewer.delete_task(1)

    mock_session.delete.assert_called_once_with(
        fake_task
    )

    mock_session.commit.assert_called_once()


@patch("viewer.db.session")
@patch("viewer.Task")
def test_complete_task(mock_task, mock_session):

    fake_task = MagicMock()
    fake_task.completed = False

    mock_task.query.get_or_404.return_value = fake_task

    Viewer.complete_task(1)

    assert fake_task.completed is True

    mock_session.commit.assert_called_once()


@patch("viewer.db.session")
@patch("viewer.Task")
def test_update_priority(mock_task, mock_session):

    fake_task = MagicMock()

    mock_task.query.get_or_404.return_value = fake_task

    Viewer.update_priority(
        1,
        "Low"
    )

    assert fake_task.priority == "Low"

    mock_session.commit.assert_called_once()


@patch("viewer.Task")
def test_get_all_tasks(mock_task):

    fake_tasks = [
        MagicMock(),
        MagicMock()
    ]

    mock_task.query.all.return_value = fake_tasks

    result = Viewer.get_all_tasks()

    assert len(result) == 2



def test_total_tasks(monkeypatch):

    tasks = [
        MagicMock(),
        MagicMock(),
        MagicMock()
    ]

    monkeypatch.setattr(
        "task_reporter.Viewer.get_all_tasks",
        lambda: tasks
    )

    assert TaskReporter.get_total_tasks() == 3


def test_completed_tasks(monkeypatch):

    t1 = MagicMock()
    t1.completed = True

    t2 = MagicMock()
    t2.completed = False

    monkeypatch.setattr(
        "task_reporter.Viewer.get_all_tasks",
        lambda: [t1, t2]
    )

    assert TaskReporter.get_completed_tasks() == 1


def test_incomplete_tasks(monkeypatch):

    t1 = MagicMock()
    t1.completed = True

    t2 = MagicMock()
    t2.completed = False

    monkeypatch.setattr(
        "task_reporter.Viewer.get_all_tasks",
        lambda: [t1, t2]
    )

    assert TaskReporter.get_incomplete_tasks() == 1


def test_completion_rate(monkeypatch):

    t1 = MagicMock()
    t1.completed = True

    t2 = MagicMock()
    t2.completed = True

    t3 = MagicMock()
    t3.completed = False

    monkeypatch.setattr(
        "task_reporter.Viewer.get_all_tasks",
        lambda: [t1, t2, t3]
    )

    assert TaskReporter.get_completion_rate() == 66.67


def test_priority_count(monkeypatch):

    t1 = MagicMock()
    t1.priority = "High"

    t2 = MagicMock()
    t2.priority = "High"

    t3 = MagicMock()
    t3.priority = "Low"

    monkeypatch.setattr(
        "task_reporter.Viewer.get_all_tasks",
        lambda: [t1, t2, t3]
    )

    assert TaskReporter.get_priority_count("High") == 2


def test_get_report(monkeypatch):

    monkeypatch.setattr(
        TaskReporter,
        "get_total_tasks",
        lambda: 5
    )

    monkeypatch.setattr(
        TaskReporter,
        "get_completed_tasks",
        lambda: 2
    )

    monkeypatch.setattr(
        TaskReporter,
        "get_incomplete_tasks",
        lambda: 3
    )

    monkeypatch.setattr(
        TaskReporter,
        "get_completion_rate",
        lambda: 40.0
    )

    monkeypatch.setattr(
        TaskReporter,
        "get_priority_count",
        lambda priority: 1
    )

    report = TaskReporter.get_report()

    assert report["total_tasks"] == 5
    assert report["completed_tasks"] == 2
    assert report["incomplete_tasks"] == 3

def test_completion_rate_empty_task_list(monkeypatch):
    monkeypatch.setattr("task_reporter.Viewer.get_all_tasks", lambda: [])

    assert TaskReporter.get_completion_rate() == 0

def test_index_route():

    with app.test_client() as client:

        with patch(
            "app.Viewer.get_all_tasks"
        ) as mock_tasks, patch(
            "app.TaskReporter.get_report"
        ) as mock_report:

            mock_tasks.return_value = []

            mock_report.return_value = {
                "total_tasks": 0,
                "completed_tasks": 0,
                "incomplete_tasks": 0,
                "completion_rate": 0,
                "high_priority": 0,
                "medium_priority": 0,
                "low_priority": 0
            }

            response = client.get("/")

            assert response.status_code == 200


def test_add_route():

    with app.test_client() as client:

        with patch(
            "app.Viewer.add_task"
        ) as mock_add:

            response = client.post(
                "/add",
                data={
                    "title": "Homework",
                    "priority": "High"
                }
            )

            mock_add.assert_called_once()
            mock_add.assert_called_once_with("Homework", "High")
            assert response.status_code == 302


def test_complete_route():

    with app.test_client() as client:

        with patch(
            "app.Viewer.complete_task"
        ) as mock_complete:

            response = client.get("/complete/1")

            mock_complete.assert_called_once_with(1)

            assert response.status_code == 302


def test_delete_route():

    with app.test_client() as client:

        with patch(
            "app.Viewer.delete_task"
        ) as mock_delete:

            response = client.get("/delete/1")

            mock_delete.assert_called_once_with(1)

            assert response.status_code == 302


def test_update_priority_route():

    with app.test_client() as client:

        with patch(
            "app.Viewer.update_priority"
        ) as mock_update:

            response = client.post(
                "/priority/1",
                data={
                    "priority": "Low"
                }
            )

            mock_update.assert_called_once_with(
                1,
                "Low"
            )

            assert response.status_code == 302


# Used to demo deployment fail
# @patch("viewer.db.session")
# @patch("viewer.Task")
# def test_update_priority_fail(mock_task, mock_session):

#     fake_task = MagicMock()

#     mock_task.query.get_or_404.return_value = fake_task

#     Viewer.update_priority(
#         1,
#         "Low"
#     )

#     assert fake_task.priority == "High"

#     mock_session.commit.assert_called_once()