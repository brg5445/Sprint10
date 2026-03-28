# api_final
api final
# Yatube API

## Описание
API для социальной сети Yatube

## Установка
git clone ...
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver


## Примеры

### Получить посты
GET /api/v1/posts/

### Создать пост
POST /api/v1/posts/

### Подписка
POST /api/v1/follow/
{
  "following": "username"
}
