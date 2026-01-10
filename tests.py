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