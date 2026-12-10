import time
import pytest
import requests
import os
from dotenv import load_dotenv
load_dotenv()
BASE_URL = "https://gorest.co.in/public/v2/users"
TOKEN = os.getenv("GOREST_TOKEN")


@pytest.fixture(scope = "session")
def auth_headers():
    return {
        "Authorization": f"Bearer {TOKEN}",
        "Accept": "application/json",
        "Content-Type": "application/json"
    }


@pytest.fixture
def user_payload():
    unique_email = f"alex_qa_{int(time.time() * 1000)}@email.com"
    return {
        "name": "Alex QA",
        "gender": "male", 
        "email": unique_email,
        "status": "active"
    }

@pytest.fixture
def created_user(auth_headers, user_payload):
    # Создаем юзера
    response = requests.post(BASE_URL, json=user_payload, headers=auth_headers)
    assert response.status_code == 201, f"Не удалось создать юзера: {response.text}"
    user_data = response.json()

    yield user_data

    # Убираем за собой после теста
    user_id = user_data['id']
    requests.delete(f"{BASE_URL}/{user_id}", headers = auth_headers)