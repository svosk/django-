# View (представление) — функция или класс, которая получает HTTP-запрос
# и возвращает HTTP-ответ (обычно рендеренный HTML-шаблон)
# Каждый URL-адрес связан с одним view

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate, update_session_auth_hash
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib import messages
from django.views.decorators.http import require_POST
from .models import News, Comment
from .forms import RegisterForm, CommentForm, NewsForm
from django.contrib.auth.models import User


# проверка
def is_staff_or_super(user):
    # Возвращает True, если пользователь staff или superuser
    # Используется в декораторе @user_passes_test
    return user.is_active and (user.is_staff or user.is_superuser)


# главная страница
def home(request):
    # News.objects.all() получить все объекты из таблицы News
    # только первые 3 (они уже отсортированы по -published_at в Meta)
    latest_news = News.objects.all()[:3]

    # render(request, 'шаблон.html', контекст) — рендерит шаблон
    # и передаёт в него данные через словарь контекста
    return render(request, 'home.html', {'latest_news': latest_news})


# страница контактов
def contacts(request):
    return render(request, 'contacts.html')


# Лента новостей
def news_list(request):
    # Начинаем с полного QuerySet (все новости)
    qs = News.objects.all()

    # если в GET-параметрах есть 'q', фильтруем по заголовку
    # icontains — поиск без учёта регистра (i = case-insensitive)
    q = request.GET.get('q', '')
    if q:
        qs = qs.filter(title__icontains=q)

    # Фильтр по рубрике
    category = request.GET.get('category', '')
    if category:
        qs = qs.filter(category=category)

    # Сортировка: если передан параметр 'sort=asc' — по возрастанию даты
    # По умолчанию — убывание (самые новые сначала, задано в Meta модели)
    sort = request.GET.get('sort', 'desc')
    if sort == 'asc':
        qs = qs.order_by('published_at')
    else:
        qs = qs.order_by('-published_at')

    return render(request, 'news/news_list.html', {
        'news_list': qs,
        'q': q,
        'sort': sort,
        'category': category,
    })


# страница отдельной новости
def news_detail(request, pk):
    # get_object_or_404: получить объект по pk
    # Если не найден — вернуть страницу 404 вместо ошибки сервера
    news = get_object_or_404(News, pk=pk)

    # Получаем все комментарии к этой новости через related_name='comments'
    comments = news.comments.all()

    # Форма комментария — только для авторизованных пользователей
    form = None
    if request.user.is_authenticated:
        if request.method == 'POST':
            # request.POST — данные из формы, request.FILES — загружаемые файлы
            form = CommentForm(request.POST)
            if form.is_valid():
                # commit=False: создаём объект Comment, но НЕ сохраняем в БД
                # Нужно, чтобы добавить автора и новость перед сохранением
                comment = form.save(commit=False)
                comment.author = request.user  # автор = текущий пользователь
                comment.news = news             # новость = текущая новость
                comment.save()                  # теперь сохраняем в БД
                # добавляем флеш-сообщение об успехе
                messages.success(request, 'Комментарий добавлен!')
                # перенаправляем на ту же страницу (чтобы не задвоить POST)
                return redirect('news_detail', pk=pk)
        else:
            form = CommentForm()  # пустая форма для GET-запроса

    return render(request, 'news/news_detail.html', {
        'news': news,
        'comments': comments,
        'form': form,
    })


# Регистрация
def register_view(request):
    # Если пользователь уже вошёл перенаправляем на главную
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            # создаёт и сохраняет нового пользователя.
            user = form.save()
            # автоматически входим после регистрации.
            login(request, user)
            messages.success(request, f'Добро пожаловать в SPILL, {user.username}!')
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'users/register.html', {'form': form})


# Вход
def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        # проверяет логин и пароль, возвращает User или None.
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Добро пожаловать, {user.username}!')
            # Если в URL был параметр 'next', перенаправляем туда.
            # Иначе на главную.
            return redirect(request.GET.get('next', '/'))
        else:
            messages.error(request, 'Неверный логин или пароль.')

    return render(request, 'users/login.html')


# Выход
def logout_view(request):
    # @require_POST используем через форму с кнопкой в шаблоне
    # удаляет сессию пользователя
    logout(request)
    return redirect('home')


# Профиль пользователя
# если пользователь не вошёл, перенаправляем на LOGIN_URL
@login_required
def profile_view(request):
    # Получаем все комментарии текущего пользователя
    user_comments = Comment.objects.filter(author=request.user).select_related('news')
    return render(request, 'users/profile.html', {'user_comments': user_comments})


# Смена пароля
@login_required
def change_password_view(request):
    if request.method == 'POST':
        # встроенная форма Django для смены пароля
        # Требует старый пароль и два раза новый
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            # update_session_auth_hash обновляет сессию, чтобы не разлогинило
            update_session_auth_hash(request, user)
            messages.success(request, 'Пароль успешно изменён!')
            return redirect('profile')
        else:
            messages.error(request, 'Пожалуйста, исправь ошибки ниже.')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'users/change_password.html', {'form': form})


# Создание новости (только staff/superuser)
@login_required
@user_passes_test(is_staff_or_super)
def news_create(request):
    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES)  # request.FILES — для картинки
        if form.is_valid():
            news = form.save(commit=False)
            news.author = request.user
            news.save()
            messages.success(request, 'Новость опубликована!')
            return redirect('news_detail', pk=news.pk)
    else:
        form = NewsForm()
    return render(request, 'news_manage/news_form.html', {'form': form, 'action': 'Создать'})


# Редактирование новости
@login_required
@user_passes_test(is_staff_or_super)
def news_edit(request, pk):
    news = get_object_or_404(News, pk=pk)
    if request.method == 'POST':
        # instance=news заполняем форму данными существующего объекта
        form = NewsForm(request.POST, request.FILES, instance=news)
        if form.is_valid():
            form.save()
            messages.success(request, 'Новость обновлена!')
            return redirect('news_detail', pk=news.pk)
    else:
        form = NewsForm(instance=news)
    return render(request, 'news_manage/news_form.html', {'form': form, 'action': 'Сохранить', 'news': news})


# Удаление новости
@login_required
@user_passes_test(is_staff_or_super)
def news_delete(request, pk):
    news = get_object_or_404(News, pk=pk)
    if request.method == 'POST':
        news.delete()
        messages.success(request, 'Новость удалена.')
        return redirect('news_list')
    return render(request, 'news_manage/news_confirm_delete.html', {'news': news})