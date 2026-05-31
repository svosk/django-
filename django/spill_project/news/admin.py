# news/admin.py
# Здесь мы регистрируем наши модели в Django Admin.
# После этого их можно редактировать через /admin/

from django.contrib import admin
from .models import News, Comment # импортируем из нашего models.py


# @admin.register(News) — декоратор, регистрирующий модель News.
# Класс NewsAdmin настраивает отображение в админке.
@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    # list_display — столбцы в списке новостей в админке.
    list_display = ['title', 'author', 'category', 'published_at', 'is_verified']

    # list_filter — фильтры справа в панели.
    list_filter = ['category', 'is_verified', 'published_at']

    # search_fields — поля, по которым работает поиск в админке.
    search_fields = ['title', 'content']

    # list_editable — поля, которые можно редактировать прямо в списке.
    list_editable = ['is_verified']

    # ordering — порядок сортировки в списке.
    ordering = ['-published_at']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['author', 'news', 'created_at', 'is_anonymous']
    list_filter = ['is_anonymous', 'created_at']
    search_fields = ['text', 'author__username']