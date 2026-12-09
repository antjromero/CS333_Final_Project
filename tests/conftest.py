import pytest

from app import app
from models import db

@pytest.fixture
def client():

    app.config["TESTING"] = True

    with app.app_context():

        db.create_all()

        with app.test_client() as client:
            yield client

        db.session.remove()
        db.drop_all()