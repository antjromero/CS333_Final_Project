from unittest.mock import MagicMock, patch
from models import Task


def test_add_task(client):
    with patch("app.db.session") as mock_session:
        response = client.post(
            "/add",
            data={"title": "Homework", "priority": "High"},
        )

        assert response.status_code == 302
        mock_session.add.assert_called_once()
        mock_session.commit.assert_called_once()

        added_task = mock_session.add.call_args[0][0]
        assert isinstance(added_task, Task)
        assert added_task.title == "Homework"
        assert added_task.priority == "High"