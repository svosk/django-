# news/models.py
# Модели = таблицы в базе данных.
# Каждый класс — одна таблица. Каждое поле класса — столбец таблицы.

from django.db import models
from django.contrib.auth.models import User # встроенная модель пользователя Django


# ──────────────────────────────────────────────
# Модель News — таблица новостей
# ──────────────────────────────────────────────
class News(models.Model):

    # CharField — строка с ограниченной длиной.
    # max_length=200 — максимум 200 символов.
    title = models.CharField(max_length=200, verbose_name='Заголовок')

    # TextField — длинный текст без ограничения.
    content = models.TextField(verbose_name='Содержание')

    # Короткое описание для карточки в ленте (не полный текст).
    short_description = models.TextField(max_length=500, verbose_name='Краткое описание')

    # Рубрика: выбор из списка констант.
    # Это поле реализует три рубрики SPILL.
    CATEGORY_CHOICES = [
        ('glushilka', '🔇 Глушилка'),
        ('blind_zone', '🌫 Слепая зона'),
        ('proof_or_spill', '🔍 Пруф или слит'),
        ('general', '📰 Общее'),
    ]
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='general',
        verbose_name='Рубрика'
    )

    # ForeignKey — связь «многие к одному».
    # Каждая новость написана одним автором (User).
    # on_delete=SET_NULL: если пользователь удалён, автор = NULL (не удаляем новость).
    # null=True, blank=True: поле может быть пустым.
    author = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Автор'
    )

    # DateTimeField — дата и время.
    # auto_now_add=True: дата устанавливается автоматически при создании.
    published_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата публикации')

    # ImageField — поле для загрузки изображений.
    # upload_to='news_images/' — файлы сохраняются в media/news_images/
    # blank=True: можно не прикреплять картинку.
    image = models.ImageField(
        upload_to='news_images/',
        blank=True,
        null=True,
        verbose_name='Изображение'
    )

    # BooleanField — логическое поле (True/False).
    # is_verified: проверена ли новость редакцией.
    is_verified = models.BooleanField(default=False, verbose_name='Проверено редакцией')

    # class Meta — метаданные модели (не поля таблицы).
    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'
        # Сортировка по умолчанию: сначала самые новые (минус = по убыванию)
        ordering = ['-published_at']

    # __str__ — строковое представление объекта.
    # Используется в админке и при выводе в шаблонах.
    def __str__(self):
        return self.title


# ──────────────────────────────────────────────
# Модель Comment — таблица комментариев
# ──────────────────────────────────────────────
class Comment(models.Model):

    # Поле 1: ссылка на новость (ForeignKey).
    # on_delete=CASCADE: если новость удалена — удаляем все её комментарии.
    news = models.ForeignKey(
        News,
        on_delete=models.CASCADE,
        related_name='comments',  # news.comments.all() — получить все комментарии новости
        verbose_name='Новость'
    )

    # Поле 2: ссылка на пользователя.
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор комментария'
    )

    # Поле 3: текст комментария.
    text = models.TextField(verbose_name='Текст комментария')

    # Поле 4: дата создания.
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата комментария')

    # Поле 5: анонимный режим.
    # Если True — имя пользователя скрыто, виден только «Аноним».
    is_anonymous = models.BooleanField(default=False, verbose_name='Анонимный режим')

    class Meta:
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'
        ordering = ['created_at']  # сначала старые (хронологически)

    def __str__(self):
        return f'Комментарий от {self.author} к «{self.news.title}»'