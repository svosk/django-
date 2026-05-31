
# Главный файл маршрутов (URL-конфигурация)
# какой view вызвать по URL

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static # для media-файлов в режиме разработки

urlpatterns = [
    # встроенная панель администратора Django
    path('admin/', admin.site.urls),

    # все остальные URL передаём в news/urls.py
    path('', include('news.urls')),
]

# В режиме разработки Django сам отдаёт media-файлы
# а так этим занимается nginx/apache
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)