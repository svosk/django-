# Тесты проверяют, что наш код работает правильно.
# pytest-django позволяет писать тесты как обычные функции с @pytest.mark.django_db

import pytest
from django.test import Client  # Client — тестовый HTTP-клиент Django
from django.urls import reverse  # reverse('name') → URL по имени
from django.contrib.auth.models import User
from .models import News, Comment


# Фикстуры (вспомогательные объекты для тестов)

@pytest.fixture
def user(db):
    # Создаём тестового пользователя
    # db — фикстура pytest-django, даёт доступ к базе данных в тесте
    return User.objects.create_user(username='testuser', password='testpass123')


@pytest.fixture
def staff_user(db):
    # пользователь с правами staff
    return User.objects.create_user(username='staffuser', password='testpass123', is_staff=True)


@pytest.fixture
def news_item(db, user):
    # тестовая новость
    return News.objects.create(
        title='Тестовая сенсация',
        content='Полный текст новости.',
        short_description='Краткое описание.',
        author=user,
        category='general',
    )


# ТЕСТ 1: создание новости
@pytest.mark.django_db
def test_news_creation(user):
    # Проверяем, что объект News создаётся корректно
    news = News.objects.create(
        title='Слив дня',
        content='Текст.',
        short_description='Коротко.',
        author=user,
    )
    # assert если условие False, тест падает с ошибкой
    assert news.title == 'Слив дня'
    assert news.author == user
    assert news.is_verified == False  # по умолчанию не проверено


# ТЕСТ 2: строковое представление новости
@pytest.mark.django_db
def test_news_str(news_item):
    # __str__ должен возвращать заголовок
    assert str(news_item) == 'Тестовая сенсация'


# ТЕСТ 3: создание комментария
@pytest.mark.django_db
def test_comment_creation(user, news_item):
    comment = Comment.objects.create(
        news=news_item,
        author=user,
        text='Это комментарий.',
        is_anonymous=False,
    )
    assert comment.text == 'Это комментарий.'
    assert comment.news == news_item


# ТЕСТ 4: главная страница отдаёт 200
@pytest.mark.django_db
def test_home_page(client):
    # client — встроенная фикстура pytest-django (тестовый браузер)
    # reverse('home') = '/'
    # response.status_code == 200 означает успешный ответ
    url = reverse('home')
    response = client.get(url)
    assert response.status_code == 200


# ТЕСТ 5: страница новостей отдаёт 200
@pytest.mark.django_db
def test_news_list_page(client):
    url = reverse('news_list')
    response = client.get(url)
    assert response.status_code == 200


# ТЕСТ 6: страница конкретной новости
@pytest.mark.django_db
def test_news_detail_page(client, news_item):
    url = reverse('news_detail', kwargs={'pk': news_item.pk})
    response = client.get(url)
    assert response.status_code == 200
    # Проверяем, что заголовок присутствует в ответе
    assert b'Тестовая сенсация' in response.content


# ТЕСТ 7: регистрация нового пользователя
@pytest.mark.django_db
def test_user_registration(client):
    url = reverse('register')
    data = {
        'username': 'newuser',
        'email': 'new@spill.ru',
        'password1': 'Complex!Pass2024',
        'password2': 'Complex!Pass2024',
    }
    response = client.post(url, data)
    # После успешной регистрации — редирект (302) на главную
    assert response.status_code == 302
    # Пользователь создан в БД
    assert User.objects.filter(username='newuser').exists()


# ТЕСТ 8: защита создания новостей для не-staff
@pytest.mark.django_db
def test_news_create_requires_staff(client, user):
    # Входим как обычный пользователь (не staff)
    client.login(username='testuser', password='testpass123')
    url = reverse('news_create')
    response = client.get(url)
    # Обычный пользователь должен получить редирект (302) — нет прав
    assert response.status_code == 302