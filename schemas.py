from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

# Схема для пользователя
class UserSchema(BaseModel):
    email: EmailStr
    fam: str
    name: str
    otc: Optional[str] = None
    phone: str

# Схема для координат
class CoordsSchema(BaseModel):
    latitude: str
    longitude: str
    height: str

# Схема для уровня сложности
class LevelSchema(BaseModel):
    winter: Optional[str] = ""
    summer: Optional[str] = ""
    autumn: Optional[str] = ""
    spring: Optional[str] = ""

# Схема для изображений
class ImageSchema(BaseModel):
    data: str  # base64 строка
    title: str

# Главная схема для метода submitData
class PerevalSchema(BaseModel):
    beauty_title: str
    title: str
    other_titles: Optional[str] = None
    connect: Optional[str] = ""
    add_time: datetime
    user: UserSchema
    coords: CoordsSchema
    level: LevelSchema
    images: List[ImageSchema]

# Ответ для метода PATCH
class PatchResponse(BaseModel):
    state: int  # 1 - успех, 0 - ошибка
    message: str