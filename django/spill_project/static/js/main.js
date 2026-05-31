

// Мобильное меню
const burger = document.getElementById('navBurger');
const navLinks = document.getElementById('navLinks');

if (burger) {
  burger.addEventListener('click', () => {
    // toggle('open') — добавляет класс 'open' если нет, убирает если есть
    navLinks.classList.toggle('open');
    burger.classList.toggle('open');
  });
}

// Автозакрытие flash-сообщений через 4 секунды
document.querySelectorAll('.flash-msg').forEach(msg => {
  setTimeout(() => {
    // Плавное исчезновение
    msg.style.opacity = '0';
    msg.style.transform = 'translateX(120%)';
    msg.style.transition = 'all 0.4s ease';
    setTimeout(() => msg.remove(), 400);
  }, 4000);
});

// Плавная прокрутка к якорям
document.querySelectorAll('a[href^="#"]').forEach(link => {
  link.addEventListener('click', e => {
    const target = document.querySelector(link.getAttribute('href'));
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
});