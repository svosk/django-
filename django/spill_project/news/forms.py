# Формы Django связывают HTML-форму с моделью или просто валидируют данные
# ModelForm автоматически создаёт форму на основе полей модели

from django import forms
from django.contrib.auth.forms import UserCreationForm # встроенная форма регистрации
from django.contrib.auth.models import User
from .models import News, Comment


# форма регистрации
class RegisterForm(UserCreationForm):
    # Добавляем поле email к стандартной форме регистрации
    # required=True  поле обязательно
    email = forms.EmailField(required=True, label='Email')

    # class Meta говорит используй модель User и эти поля
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    # __init__ — переопределяем конструктор, чтобы добавить CSS-классы
    # для красивого отображения полей в нашем шаблоне
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Добавляем CSS-класс 'spill-input' ко всем полям формы
        for field in self.fields.values():
            field.widget.attrs['class'] = 'spill-input'
            field.widget.attrs['autocomplete'] = 'off'


# форма комментария
class CommentForm(forms.ModelForm):

    class Meta:
        model = Comment
        # Пользователь заполняет только текст и анонимность
        # author и news заполняются автоматически в view
        fields = ['text', 'is_anonymous']
        labels = {
            'text': 'Твой комментарий',
            'is_anonymous': 'Скрыть имя (анонимный режим 🕶)'
        }
        widgets = {
            # многострочное текстовое поле rows=4 высота 4 строки
            'text': forms.Textarea(attrs={'class': 'spill-input', 'rows': 4, 'placeholder': 'Напиши что думаешь...'}),
        }


# форма создания/редактирования новости
class NewsForm(forms.ModelForm):

    class Meta:
        model = News
        # Автор устанавливается автоматически (текущий пользователь)
        # published_at тоже автоматически (auto_now_add)
        fields = ['title', 'short_description', 'content', 'category', 'image', 'is_verified']
        labels = {
            'title': 'Заголовок',
            'short_description': 'Краткое описание (для карточки)',
            'content': 'Полный текст',
            'category': 'Рубрика',
            'image': 'Изображение',
            'is_verified': 'Пометить как проверенное',
        }
        widgets = {
            'title': forms.TextInput(attrs={'class': 'spill-input', 'placeholder': 'Заголовок сенсации...'}),
            'short_description': forms.Textarea(attrs={'class': 'spill-input', 'rows': 3}),
            'content': forms.Textarea(attrs={'class': 'spill-input', 'rows': 10}),
            'category': forms.Select(attrs={'class': 'spill-input'}),
        }