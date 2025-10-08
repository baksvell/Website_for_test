# 🛠️ Руководство по разработке

Это руководство поможет вам настроить локальную среду разработки для платформы обучения тестированию.

## 📋 Предварительные требования

### Обязательные
- **Python 3.10+** - для бэкенда
- **Node.js 18+** - для фронтенда
- **Git** - для управления версиями
- **PostgreSQL** - база данных (или SQLite для разработки)

### Рекомендуемые
- **VS Code** - редактор кода
- **Postman** - для тестирования API
- **Docker** - для контейнеризации (опционально)

## 🚀 Быстрая настройка

### 1. Клонирование репозитория

```bash
git clone https://github.com/your-username/testing-learning-platform.git
cd testing-learning-platform
```

### 2. Настройка Backend

```bash
cd backend

# Создание виртуального окружения
python -m venv venv

# Активация виртуального окружения
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# Установка зависимостей
pip install -r requirements.txt

# Создание файла .env
cp .env.example .env
# Отредактируйте .env файл с вашими настройками

# Запуск приложения
uvicorn main:app --reload
```

Backend будет доступен по адресу: `http://localhost:5000`

### 3. Настройка Frontend

```bash
cd frontend

# Установка зависимостей
npm install

# Создание файла .env.local
cp env.example .env.local
# Отредактируйте .env.local файл

# Запуск приложения
npm run dev
```

Frontend будет доступен по адресу: `http://localhost:3000`

## 🔧 Конфигурация

### Backend (.env)

```env
# База данных
DATABASE_URL=sqlite:///test_website.db
# или для PostgreSQL:
# DATABASE_URL=postgresql://user:password@localhost:5432/testing_learning

# JWT
JWT_SECRET_KEY=your-secret-key-here

# FastAPI
DEBUG=True
```

### Frontend (.env.local)

```env
NEXT_PUBLIC_API_URL=http://localhost:5000/api
```

## 🗄️ База данных

### SQLite (по умолчанию)

База данных создается автоматически при первом запуске.

### PostgreSQL

1. Установите PostgreSQL
2. Создайте базу данных:
```sql
CREATE DATABASE testing_learning;
```
3. Обновите `DATABASE_URL` в `.env` файле
4. Запустите приложение для создания таблиц

### Миграции

```bash
# Создание миграции
flask db migrate -m "Описание изменений"

# Применение миграции
flask db upgrade
```

## 🧪 Тестирование

### Backend тесты

```bash
cd backend

# Установка тестовых зависимостей
pip install pytest pytest-asyncio httpx

# Запуск тестов
pytest

# Запуск с покрытием
pytest --cov=main
```

### Frontend тесты

```bash
cd frontend

# Запуск тестов
npm test

# Запуск с покрытием
npm run test:coverage
```

### E2E тесты

```bash
# Установка Playwright
npm install -D @playwright/test

# Запуск E2E тестов
npx playwright test
```

## 📝 Разработка

### Структура Backend

```
backend/
├── main.py             # Основное приложение FastAPI
├── api_extensions.py   # Дополнительные эндпоинты
├── models/             # Модели базы данных (в main.py)
├── schemas/            # Pydantic схемы (в main.py)
├── services/           # Бизнес-логика
│   ├── auth_service.py
│   └── task_service.py
├── utils/              # Утилиты
│   ├── validators.py
│   └── helpers.py
└── tests/              # Тесты
    ├── test_auth.py
    └── test_tasks.py
```

### Структура Frontend

```
frontend/
├── app/                # App Router (Next.js 14)
│   ├── globals.css     # Глобальные стили
│   ├── layout.tsx      # Корневой layout
│   ├── page.tsx        # Главная страница
│   ├── (auth)/         # Группа маршрутов аутентификации
│   │   ├── login/
│   │   └── register/
│   ├── dashboard/      # Панель управления
│   └── tasks/          # Задания
├── components/         # Переиспользуемые компоненты
│   ├── ui/             # UI компоненты
│   ├── forms/          # Формы
│   └── layout/         # Компоненты макета
├── contexts/           # React контексты
├── hooks/              # Кастомные хуки
├── lib/                # Утилиты и конфигурация
├── types/              # TypeScript типы
└── utils/              # Вспомогательные функции
```

### Соглашения по коду

#### Python (Backend)
- Используйте **PEP 8** для стиля кода
- Документируйте функции с помощью docstrings
- Используйте type hints
- Следуйте принципам SOLID
- Используйте Pydantic для валидации данных

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from typing import Optional

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

@app.post("/users/", response_model=UserResponse)
async def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """
    Создает нового пользователя в системе.
    
    Args:
        user: Данные пользователя для создания
        db: Сессия базы данных
        
    Returns:
        UserResponse: Созданный пользователь
        
    Raises:
        HTTPException: Если пользователь уже существует
    """
    # Реализация
```

#### TypeScript (Frontend)
- Используйте **ESLint** и **Prettier**
- Следуйте правилам **Airbnb Style Guide**
- Используйте строгую типизацию
- Документируйте компоненты с помощью JSDoc

```typescript
interface User {
  id: number;
  username: string;
  email: string;
  level: number;
  experience: number;
}

/**
 * Компонент для отображения информации о пользователе
 * @param user - Данные пользователя
 * @param showLevel - Показывать ли уровень пользователя
 */
const UserCard: React.FC<{ user: User; showLevel?: boolean }> = ({ 
  user, 
  showLevel = true 
}) => {
  // Реализация
};
```

## 🔍 Отладка

### Backend

```bash
# Запуск с отладчиком
python -m pdb app.py

# Логирование
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Frontend

```bash
# Запуск с отладкой
npm run dev

# Проверка типов
npm run type-check

# Линтинг
npm run lint
```

### Инструменты разработки

- **Chrome DevTools** - для отладки фронтенда
- **Postman** - для тестирования API
- **pgAdmin** - для работы с PostgreSQL
- **VS Code Extensions**:
  - Python
  - TypeScript
  - Tailwind CSS IntelliSense
  - REST Client

## 🚀 Сборка для продакшена

### Backend

```bash
cd backend

# Установка зависимостей для продакшена
pip install -r requirements.txt

# Запуск с Uvicorn
uvicorn main:app --host 0.0.0.0 --port 5000
```

### Frontend

```bash
cd frontend

# Сборка для продакшена
npm run build

# Запуск продакшен сервера
npm start
```

## 📦 Docker (опционально)

### Backend Dockerfile

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "5000"]
```

### Frontend Dockerfile

```dockerfile
FROM node:18-alpine

WORKDIR /app

COPY package*.json ./
RUN npm ci --only=production

COPY . .
RUN npm run build

EXPOSE 3000

CMD ["npm", "start"]
```

### Docker Compose

```yaml
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "5000:5000"
    environment:
      - DATABASE_URL=postgresql://postgres:password@db:5432/testing_learning
    depends_on:
      - db

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_API_URL=http://localhost:5000/api

  db:
    image: postgres:13
    environment:
      - POSTGRES_DB=testing_learning
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

## 🔄 CI/CD

### GitHub Actions

```yaml
name: CI/CD

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  backend-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      - name: Install dependencies
        run: |
          cd backend
          pip install -r requirements.txt
      - name: Run tests
        run: |
          cd backend
          pytest

  frontend-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'
      - name: Install dependencies
        run: |
          cd frontend
          npm ci
      - name: Run tests
        run: |
          cd frontend
          npm test
      - name: Build
        run: |
          cd frontend
          npm run build
```

## 📚 Полезные ресурсы

### Документация
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Next.js Documentation](https://nextjs.org/docs)
- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)

### Инструменты
- [Postman](https://www.postman.com/) - API тестирование
- [pgAdmin](https://www.pgadmin.org/) - PostgreSQL администрирование
- [VS Code](https://code.visualstudio.com/) - редактор кода

### Обучение
- [Python Best Practices](https://docs.python-guide.org/)
- [React Best Practices](https://react.dev/learn)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)

## 🤝 Вклад в проект

1. **Fork** репозитория
2. Создайте **feature branch**: `git checkout -b feature/amazing-feature`
3. **Commit** изменения: `git commit -m 'Add amazing feature'`
4. **Push** в branch: `git push origin feature/amazing-feature`
5. Создайте **Pull Request**

## 📞 Поддержка

Если у вас возникли проблемы:

1. Проверьте [Issues](https://github.com/your-repo/issues)
2. Создайте новый issue с подробным описанием
3. Обратитесь к сообществу в Discussions

---

**Удачной разработки! 🚀**
