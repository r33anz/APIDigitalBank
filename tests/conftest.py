import pytest
from app import create_app
from app.extensions import db as _db
from app.services.auth_services import AuthService
from flask_jwt_extended import create_access_token


@pytest.fixture
def app():
    app = create_app("testing")
    with app.app_context():
        _db.create_all()
        yield app
        _db.session.remove()
        _db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def db(app):
    return _db


def _make_token(user):
    return create_access_token(
        identity=str(user.id),
        additional_claims={"role": user.role, "email": user.email},
    )


@pytest.fixture
def user1_headers(app):
    with app.app_context():
        u = AuthService.register_user("u1@test.com", "password123", "User One")
        token = _make_token(u)
        return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def user2_headers(app):
    with app.app_context():
        u = AuthService.register_user("u2@test.com", "password123", "User Two")
        token = _make_token(u)
        return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def admin_headers(app):
    with app.app_context():
        u = AuthService.register_user("admin@test.com", "password123", "Admin")
        u.role = "admin"
        _db.session.commit()
        token = _make_token(u)
        return {"Authorization": f"Bearer {token}"}