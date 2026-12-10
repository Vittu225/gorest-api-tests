import pytest
import requests
from conftest import BASE_URL


def test_create_user_success(auth_headers, user_payload):
    # Позитивный кейс: успешное создание юзера
    response = requests.post(BASE_URL, json=user_payload, headers=auth_headers)
    data = response.json()

    assert response.status_code == 201
    assert "id" in data
    assert data["name"] == user_payload["name"]
    assert data["email"] == user_payload["email"]

    requests.delete(f"{BASE_URL}/{data["id"]}", headers=auth_headers)


def test_get_user_by_id(auth_headers, created_user):
    # Позитивный тест: получение существующего пользователя по id
    user_id = created_user["id"]
    response = requests.get(f"{BASE_URL}/{user_id}", headers=auth_headers)
    data = response.json()

    assert response.status_code == 200
    assert data["id"] == user_id
    assert data["name"] == created_user["name"]
    assert data["email"] == created_user["email"]


def test_create_user_without_token(user_payload):
    response = requests.post(BASE_URL, json=user_payload)
    assert response.status_code == 401



def test_create_user_duplicate_email(auth_headers, created_user):
    # Негативный кейс: попытка создать юзера с уже занятым email
    duplicate_payload = {
        "name": "Duplicate User",
        "gender": "male",
        "email": created_user["email"],
        "status": "active"
    }
    response = requests.post(BASE_URL, json=duplicate_payload, headers=auth_headers)
    data = response.json()

    assert response.status_code == 422
    assert data[0]["field"] == "email"
    assert "already been taken" in data[0]["message"]

@pytest.mark.parametrize("invalid_field, invalid_value", [
    ("name", ""),
    ("email", "not_an_email.com"),
    ("gender", "zombi"),
    ("status", "uknown")
])
def test_create_user_invalid_fields(auth_headers, user_payload, invalid_field, invalid_value):
    # Негативный кейс: проверка валидации обязательных полей
    user_payload[invalid_field] = invalid_value
    response = requests.post(BASE_URL, json=user_payload, headers=auth_headers)
    data = response.json()

    assert response.status_code == 422
    assert data[0]["field"] == invalid_field