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

def get_token():
    client.post("/auth/register", json={
        "email": "task_user@email.com",
        "username": "task_user",
        "password": "senha123"
    })
    response = client.post("/auth/login", data={
        "username": "task_user",
        "password": "senha123"
    })
    return response.json()["access_token"]

def test_create_task():
    token = get_token()
    response = client.post("/tasks/", json={
        "title": "Estudar FastAPI",
        "description": "Ver a documentação oficial",
        "priority": "high",
        "status": "pending"
    }, headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 201
    assert response.json()["title"] == "Estudar FastAPI"

def test_list_tasks():
    token = get_token()
    response = client.get("/tasks/", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_task_unauthorized():
    response = client.post("/tasks/", json={"title": "Sem token"})
    assert response.status_code == 401
