from fastapi.testclient import TestClient
from main import app  # Импортируем твое приложение

# Создаем клиента для тестов
client = TestClient(app)

# Тест 1: Проверяем, что главная страница выдает 404 (так как у нас нет обработчика для "/")
def test_read_main():
    response = client.get("/")
    assert response.status_code == 404
    print("\nТест главной страницы пройден!")

# Тест 2: Проверяем, что документация Docs доступна
def test_read_docs():
    response = client.get("/docs")
    assert response.status_code == 200
    print("Тест документации пройден!")

# Тест 3: Попытка получить несуществующий перевал
def test_get_nonexistent_pereval():
    response = client.get("/submitData/999999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Запись не найдена"}
    print("Тест обработки ошибок пройден!")


### Шаг 2: Усиливаем тесты при помощи теста-цепочки

# Тест 4: Цепочка - Создаем перевал и тут же его читаем
def test_create_and_get_pereval():
    # Данные для нового перевала
    new_data = {
        "beauty_title": "пер.",
        "title": "Тестовый перевал",
        "other_titles": "Тест",
        "connect": "",
        "add_time": "2026-01-10T10:30:00",
        "user": {
            "email": "test@test.com",
            "fam": "Иванов",
            "name": "Иван",
            "phone": "89001112233"
        },
        "coords": {"latitude": "45.34", "longitude": "7.12", "height": "1200"},
        "level": {"winter": "1A", "summer": "1A", "autumn": "1A", "spring": "1A"},
        "images": [{"data": "base64_string", "title": "Седловина"}]
    }

    # 1. Отправляем (POST)
    post_resp = client.post("/submitData", json=new_data)
    assert post_resp.status_code == 200
    pereval_id = post_resp.json().get("id")

    # 2. Сразу запрашиваем его по полученному ID (GET)
    get_resp = client.get(f"/submitData/{pereval_id}")
    assert get_resp.status_code == 200
    assert get_resp.json()["title"] == "Тестовый перевал"
    print(f"Тест-цепочка пройден успешно! ID: {pereval_id}")