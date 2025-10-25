# Куда пойти — Москва глазами Артёма

Сайт с информацией о интересных местах Москвы.
[Демка сайта](https://notfounduser404.pythonanywhere.com/)

## О проекте
* Карта Москвы с интересными местами.
* При клике по метке подгружается информация с деталями места и показывается в сайдбаре.
* Админка: удобное рекдактирование мест, WYSIWYG-редактор для описаний, загрузка фотографий с превью и перетаскиванием для задания порядка.

## Технический стек
* Backend: Django
* БД: PostgreSQL
* ГЕО: собственная сборка GeoJSON на сервере
* Админка: django-admin-sortable (drag-and-drop сортировка фото), django-ckeditor-5 (WYSIWYG)
* Шаблоны: Django Templates

Структура данных (медели)
* Place
    * title: str
    * short_description: CKEditor5Field
    * long_description: CKEditor5Field
    * lng: Decimal
    * lat: Decimal
* PlaceImage
    * place: FK -> Place(related_name='images')
    * image: ImageField
    * position: int (порядок показа)
    * Meta.ordering = ('position',)

## API
* GET /places/<id>/
    * Ответ JSON строго в формате фронтенда: 
        {
            "title": "Название места",
            "imgs": ["1.jpg", "2.jpg"],
            "description_short": "...",
            "description_long": "...",
            "coordinates": {
                "lng": "37.64912239999976",
                "lat": "55.77754550000014"
            }
        } // Координаты в виде строк.
    * Список точек карты подается в шаблон как GeoJSON:
        * FeatureCollection, у каждой Feature:
            * geometry: Point с coordinates [lng, lat] - числа
            * properties: {title, placeId, detailsUrl}

## Переменные окружения (.env)
### Обязательные

* DEBUG - True/False
* SECRET_KEY - секретный ключ
* DATABASE_URL - строка подключения к БД
* PG_CONN_MAX_AGE - время соединения с БД

## Установка и запуск (локально)
* Установите зависимости: pip install -r requirements.txt
* Создайте .env из .env.example и заполните
* Примените миграции: ./manage.py migrate
* Создайте суперпользователя: ./manage.py createsuperuser
* Запустите сервер: ./manage.py runserver