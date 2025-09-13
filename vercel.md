# Деплой на Vercel (контейнер)

1. В корне репозитория уже присутствует `Dockerfile`.
2. Убедитесь, что в `requirements.txt` присутствуют `gunicorn` и `whitenoise`.
3. Создайте Secrets в Vercel: `DJANGO_SECRET_KEY`, `ALLOWED_HOSTS` (через запятую), опционально `ADMIN_USERNAME` и `ADMIN_PASSWORD`.
4. В настройках Vercel выберите "Import Project" -> Docker.
5. При необходимости укажите переменные окружения.
6. Vercel будет билдить контейнер и запускать его.

Примечание: Vercel оптимизирован для бессерверных приложений и статических сайтов. Для Django обычно проще использовать платформы типа Render, Railway или Heroku, но контейнерный деплой через Vercel возможен.

Рекомендуемые переменные окружения (Secrets) для продакшена:

- DJANGO_SECRET_KEY: длинная случайная строка (не храните в репозитории)
- DJANGO_DEBUG: False
- ALLOWED_HOSTS: example.com,www.example.com
- SECURE_SSL_REDIRECT: True
- SECURE_HSTS_SECONDS: 31536000
- SESSION_COOKIE_SECURE: True
- CSRF_COOKIE_SECURE: True
- ADMIN_USERNAME (опционально)
- ADMIN_PASSWORD (опционально)

Как добавить секреты в Vercel: Dashboard -> Project -> Settings -> Environment Variables -> Add

Если используете другой хостинг (Render/Railway), те же env vars задаются через интерфейс провайдера.
