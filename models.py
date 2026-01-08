from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from database import Base
import datetime


class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, nullable=False)
    fam = Column(String, nullable=False)
    name = Column(String, nullable=False)
    otc = Column(String)
    phone = Column(String, nullable=False)


class Coords(Base):
    __tablename__ = 'coords'
    id = Column(Integer, primary_key=True)
    latitude = Column(String, nullable=False)
    longitude = Column(String, nullable=False)
    height = Column(String, nullable=False)


class Level(Base):
    __tablename__ = 'levels'
    id = Column(Integer, primary_key=True)
    winter = Column(String, default="")
    summer = Column(String, default="")
    autumn = Column(String, default="")
    spring = Column(String, default="")


class Pereval(Base):
    __tablename__ = 'perevals'
    id = Column(Integer, primary_key=True)
    beauty_title = Column(String)
    title = Column(String, nullable=False)
    other_titles = Column(String)
    connect = Column(Text)
    add_time = Column(DateTime, default=datetime.datetime.utcnow)

    # ТО САМОЕ ПОЛЕ ИЗ ЗАДАНИЯ
    status = Column(String, default="new")

    # Связи с другими таблицами (Foreign Keys)
    user_id = Column(Integer, ForeignKey('users.id'))
    coords_id = Column(Integer, ForeignKey('coords.id'))
    level_id = Column(Integer, ForeignKey('levels.id'))

    # Настраиваем отношения, чтобы удобно доставать данные
    user = relationship("User")
    coords = relationship("Coords")
    level = relationship("Level")


class Image(Base):
    __tablename__ = 'images'
    id = Column(Integer, primary_key=True)
    pereval_id = Column(Integer, ForeignKey('perevals.id'))
    data = Column(Text, nullable=False)  # Здесь будет сама картинка (base64)
    title = Column(String)

    pereval = relationship("Pereval", back_populates="images")


# Добавляем обратную связь в Pereval для картинок
Pereval.images = relationship("Image", back_populates="pereval")