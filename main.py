from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models
import schemas
from database import engine, get_db

# Создаем таблицы в базе данных при запуске
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="ФСТР: REST API для мобильного приложения",
    description="API для отправки данных о горных перевалах туристами."
)

@app.post("/submitData")
def submit_data(data: schemas.PerevalSchema, db: Session = Depends(get_db)):
    try:
        # 1. Работаем с пользователем (ищем или создаем)
        user = db.query(models.User).filter(models.User.email == data.user.email).first()
        if not user:
            user = models.User(**data.user.dict())
            db.add(user)
            db.flush()  # Получаем ID пользователя, не закрывая транзакцию

        # 2. Сохраняем координаты
        coords = models.Coords(**data.coords.dict())
        db.add(coords)
        db.flush()

        # 3. Сохраняем уровни сложности
        level = models.Level(**data.level.dict())
        db.add(level)
        db.flush()

        # 4. Создаем запись о перевале
        new_pereval = models.Pereval(
            beauty_title=data.beauty_title,
            title=data.title,
            other_titles=data.other_titles,
            connect=data.connect,
            add_time=data.add_time,
            user_id=user.id,
            coords_id=coords.id,
            level_id=level.id,
            status="new"  # Устанавливаем статус по умолчанию
        )
        db.add(new_pereval)
        db.flush()

        # 5. Сохраняем изображения
        for img_data in data.images:
            new_image = models.Image(
                pereval_id=new_pereval.id,
                data=img_data.data,
                title=img_data.title
            )
            db.add(new_image)

        # Подтверждаем все изменения в базе
        db.commit()

        return {
            "status": 200,
            "message": "Отправлено успешно",
            "id": new_pereval.id
        }

    except Exception as e:
        db.rollback()  # Откатываем изменения при ошибке
        return {
            "status": 500,
            "message": f"Ошибка при выполнении операции: {str(e)}",
            "id": None
        }