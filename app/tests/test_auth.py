from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db

DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
Base.metadata.create_all(bind=engine)
client = TestClient(app)

def test_register_user():
    response = client.post("/auth/register", json={
        "email": "pedro@email.com",
        "username": "pedro",
        "password": "senha123"
    })
    assert response.status_code == 201
    assert response.json()["username"] == "pedro"

def test_login_user():
    client.post("/auth/register", json={
        "email": "pedro2@email.com",
        "username": "pedro2",
        "password": "senha123"
    })
    response = client.post("/auth/login", data={
        "username": "pedro2",
        "password": "senha123"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_wrong_password():
    response = client.post("/auth/login", data={
        "username": "pedro2",
        "password": "senhaerrada"
    })
    assert response.status_code == 401
