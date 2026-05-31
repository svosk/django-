# URL-маршруты приложения

from django.urls import path
from . import views


urlpatterns = [
    # '' — пустой URL = главная страница (http://127.0.0.1:8000/)
    path('', views.home, name='home'),

    # 'contacts/' views.contacts имя 'contacts'
    path('contacts/', views.contacts, name='contacts'),

    # 'news/' список всех новостей
    path('news/', views.news_list, name='news_list'),

    # 'news/5/' страница новости с id=5
    # <int:pk> Django подставит целое число из URL в параметр pk функции
    path('news/<int:pk>/', views.news_detail, name='news_detail'),

    # Регистрация, вход, выход
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Профиль и смена пароля
    path('profile/', views.profile_view, name='profile'),
    path('profile/change-password/', views.change_password_view, name='change_password'),

    # CRUD для новостей (только staff)
    path('news/create/', views.news_create, name='news_create'),
    path('news/<int:pk>/edit/', views.news_edit, name='news_edit'),
    path('news/<int:pk>/delete/', views.news_delete, name='news_delete'),
]