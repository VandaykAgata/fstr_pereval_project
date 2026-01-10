from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models
import schemas
from database import engine, get_db
import re

# Создаем таблицы
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="ФСТР: REST API для мобильного приложения",
    description="API для отправки данных о горных перевалах туристами."
)


# --- МЕТОД 1: ОТПРАВКА ДАННЫХ (УЖЕ ЕСТЬ) ---
@app.post("/submitData")
def submit_data(data: schemas.PerevalSchema, db: Session = Depends(get_db)):
    try:
        user = db.query(models.User).filter(models.User.email == data.user.email).first()
        if not user:
            user = models.User(**data.user.model_dump())
            db.add(user)
            db.flush()

        coords = models.Coords(**data.coords.model_dump())
        db.add(coords)
        db.flush()

        level = models.Level(**data.level.model_dump())
        db.add(level)
        db.flush()

        new_pereval = models.Pereval(
            beauty_title=data.beauty_title,
            title=data.title,
            other_titles=data.other_titles,
            connect=data.connect,
            add_time=data.add_time,
            user_id=user.id,
            coords_id=coords.id,
            level_id=level.id,
            status="new"
        )
        db.add(new_pereval)
        db.flush()

        for img_data in data.images:
            new_image = models.Image(
                pereval_id=new_pereval.id,
                data=img_data.data,
                title=img_data.title
            )
            db.add(new_image)

        db.commit()
        return {"status": 200, "message": "Отправлено успешно", "id": new_pereval.id}

    except Exception as e:
        db.rollback()
        return {"status": 500, "message": f"Ошибка: {str(e)}", "id": None}

# Проверка надежности пароля (из учебных данных взяла идею, решила реализовать тут)
# Загружаем "черный список" паролей
def is_password_weak(password: str):
    try:
        with open("easy_passwords.txt", "r") as f:
            weak_passwords = [line.strip() for line in f.readlines()]
        return password in weak_passwords
    except FileNotFoundError:
        return False


def check_password_strength(password: str):
    # 1. Проверка длины (минимум 8 символов)
    if len(password) < 8:
        return False, "Пароль слишком короткий (минимум 8 символов)."

    # 2. Проверка на цифры, буквы и спецсимволы
    if not re.search(r"\d", password) or not re.search(r"[A-Z]", password) or not re.search(r"\W", password):
        return False, "Пароль должен содержать цифры, заглавные буквы и спецсимволы."

    # 3. Проверка по словарю
    if is_password_weak(password):
        return False, "Этот пароль слишком распространенный и небезопасный."

    return True, "Пароль надежный."


# --- НОВЫЕ МЕТОДЫ СПРИНТА 2 ---

# 1. Получение одной записи по ID
@app.get("/submitData/{id}", response_model=schemas.PerevalSchema)
def get_pereval(id: int, db: Session = Depends(get_db)):
    pereval = db.query(models.Pereval).filter(models.Pereval.id == id).first()
    if not pereval:
        raise HTTPException(status_code=404, detail="Запись не найдена")
    return pereval


# 2. Редактирование записи (только если статус 'new')
@app.patch("/submitData/{id}", response_model=schemas.PatchResponse)
def patch_pereval(id: int, data: schemas.PerevalSchema, db: Session = Depends(get_db)):
    # 1. Ищем запись
    db_pereval = db.query(models.Pereval).filter(models.Pereval.id == id).first()

    if not db_pereval:
        return {"state": 0, "message": "Запись с таким ID не найдена."}

    # 2. Проверяем статус (только 'new'!)
    if db_pereval.status != "new":
        return {"state": 0, "message": f"Редактирование запрещено. Текущий статус: {db_pereval.status}"}

    try:
        # 3. Обновляем основные поля перевала
        db_pereval.beauty_title = data.beauty_title
        db_pereval.title = data.title
        db_pereval.other_titles = data.other_titles
        db_pereval.connect = data.connect
        db_pereval.add_time = data.add_time

        # 4. Обновляем координаты
        db_pereval.coords.latitude = data.coords.latitude
        db_pereval.coords.longitude = data.coords.longitude
        db_pereval.coords.height = data.coords.height

        # 5. Обновляем сложность
        db_pereval.level.winter = data.level.winter
        db_pereval.level.summer = data.level.summer
        db_pereval.level.autumn = data.level.autumn
        db_pereval.level.spring = data.level.spring

        # Внимание: поле db_pereval.user НЕ трогаем согласно ТЗ

        db.commit()
        return {"state": 1, "message": "Запись успешно отредактирована."}

    except Exception as e:
        db.rollback()
        return {"state": 0, "message": f"Ошибка при сохранении в базу: {str(e)}"}


# 3. Список всех записей пользователя по email
@app.get("/submitData/")
def get_user_perevals(user__email: str, db: Session = Depends(get_db)):
    perevals = db.query(models.Pereval).join(models.User).filter(models.User.email == user__email).all()
    return perevals

# Короткий способ обновить все поля объекта coords сразу(в задании этого нет, но это питоновский способ)
#for key, value in data.coords.model_dump().items():
    #setattr(db_pereval.coords, key, value)