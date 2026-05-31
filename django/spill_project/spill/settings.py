
from pathlib import Path

# BASE_DIR — путь к корневой папке проекта
# Path(__file__) путь к этому файлу
# .resolve() = абсолютный путь без ".."
# .parent.parent = два уровня вверх (из spill/ в корень)
BASE_DIR = Path(__file__).resolve().parent.parent


SECRET_KEY = 'django-insecure-spill-secret-key-change-in-production-2024'

# DEBUG=True — режим разработки. Django показывает ошибки на странице.
DEBUG = True


ALLOWED_HOSTS = []


INSTALLED_APPS = [
    'django.contrib.admin',        # панель администратора
    'django.contrib.auth',         # система авторизации
    'django.contrib.contenttypes', # система типов контента
    'django.contrib.sessions',     # сессии пользователей
    'django.contrib.messages',     # флеш-сообщения
    'django.contrib.staticfiles',  # статические файлы
    'news',                        # наше приложение
]

# MIDDLEWARE — промежуточные обработчики запросов.
# Каждый запрос проходит через них по порядку.
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',      # защита от CSRF-атак
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# ROOT_URLCONF — где Django ищет главный файл маршрутов (urls.py)
ROOT_URLCONF = 'spill.urls'

# TEMPLATES — настройки шаблонов.
# DIRS — папки, где Django ищет шаблоны.
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # папка шаблонов
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'spill.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# правила проверки при регистрации.
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'ru-ru'
TIME_ZONE = 'Europe/Moscow'
USE_I18N = True
USE_TZ = True

# STATIC_URL — URL-префикс для статических файлов (CSS, JS, шрифты)
# STATICFILES_DIRS — папки, где Django ищет статику
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

# MEDIA_URL и MEDIA_ROOT — для файлов, загружаемых пользователями
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# DEFAULT_AUTO_FIELD — тип поля id по умолчанию для моделей.
# BigAutoField = большое целое число
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# После входа пользователь попадает на главную страницу
# После выхода — тоже на главную
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/'
LOGIN_URL = '/login/'