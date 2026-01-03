---
# Отчёт по лабораторной работе — Приложение «Менеджер задач»

1. Титульная часть
-------------------

- **Автор:** Полина Москвитина
- **Группа:** 3486
- **Дата:** 03.01.2026
- **Название работы:** Разработка SPA для управления задачами (Vue 3 + FastAPI)

2. Цель работы
---------------

Кратко освоить создание одностраничного приложения на Vue 3 с маршрутизацией, компонентной архитектурой, формами и взаимодействием с серверным API (FastAPI). Ознакомиться с контейнеризацией приложений через Docker.

3. Реализованный функционал
---------------------------

- Компоненты (созданы):
  - `AppHeader.vue`, `AppFooter.vue` — шапка и подвал приложения
  - `LayoutCard.vue` — обёртка с именованными слотами
  - `TaskList.vue` — вывод списка задач с фильтрацией и сортировкой
  - `TaskItem.vue` — отображение одной задачи, emits для действий
  - `TaskForm.vue` — форма создания/редактирования задач

- Реализованы `computed` и `watch`:
  - В компоненте `TaskList.vue` реализовано вычисляемое свойство `filteredAndSortedTasks` (computed) для фильтрации и сортировки задач.
  - В формах используется реактивность `v-model` и валидация перед отправкой; при изменении ID задачи компонент `TaskForm` подгружает данные (через `watch` на проп `taskId` при необходимости).

- Использование слотов:
  - `LayoutCard.vue` предоставляет обычный слот для содержимого, именованные слоты `header` и `footer` используются в `TaskItem.vue` и страницах для заголовков и действий.

- Маршруты (созданы):
  - `/` — Главная страница
  - `/tasks` — Список задач
  - `/tasks/new` — Создание задачи
  - `/tasks/:id/edit` — Редактирование задачи
  - `*` — Страница 404

- Серверная часть (FastAPI):
  - CRUD API: `GET /api/tasks`, `GET /api/tasks/{id}`, `POST /api/tasks`, `PUT /api/tasks/{id}`, `DELETE /api/tasks/{id}`
  - Данные хранятся в `backend/tasks.json`; при каждой операции файл перезаписывается.

4. Скриншоты интерфейса
----------------------

Минимум скриншотов (поставьте свои изображения в папку `docs/screenshots/` и укажите пути):

- Главная: `docs/screenshots/home.png`
- Список задач: `docs/screenshots/tasks-list.png`
- Фильтрация/сортировка: `docs/screenshots/tasks-filter.png`
- Форма создания: `docs/screenshots/task-create.png`
- Форма редактирования: `docs/screenshots/task-edit.png`
- Страница 404: `docs/screenshots/404.png`

5. Пример кода
--------------

Короткие примеры использования компонентов и передачи событий:

```vue
<TaskItem
  v-for="task in filteredAndSortedTasks"
  :key="task.id"
  :task="task"
  @delete="deleteTask"
  @update-status="updateTaskStatus"
/>
```

Фрагмент `taskService` (axios):

```js
export const taskService = {
  getTasks() { return api.get('/tasks') },
  getTask(id) { return api.get(`/tasks/${id}`) },
  createTask(data) { return api.post('/tasks', data) },
  updateTask(id,data){ return api.put(`/tasks/${id}`, data) },
  deleteTask(id){ return api.delete(`/tasks/${id}`) }
}
```

6. JSON данные (пример)
----------------------

Пример содержимого `backend/tasks.json`:

```json
[
  {
    "id": 1,
    "title": "Создать Vue-компонент",
    "description": "Реализовать TaskItem и TaskList",
    "completed": false,
    "priority": "high",
    "category": "work",
    "important": true,
    "createdAt": "2026-01-03T10:00:00",
    "updatedAt": "2026-01-03T10:00:00"
  }
]
```

7. Инструкция по запуску (Docker)
---------------------------------

Сборка и запуск через `docker compose`:

```bash
docker compose build
docker compose up
```

После запуска:

- Фронтенд: http://localhost
- Бэкенд API: http://localhost:8000 (Swagger: `/docs`)

8. Выводы
---------

Что было изучено и достигнуто:

- Концепции Vue 3: реактивность, `v-model`, `computed`, слоты и emits
- Компонентный подход и организация проекта
- Маршрутизация с `vue-router`
- Работа с формами и валидация на клиенте
- Реализация REST API на FastAPI и хранение данных в JSON
- Контейнеризация с Docker и базовый `docker-compose`

---

Файл отчёта готов; при необходимости могу добавить реальные скриншоты и заполнить титульные данные (автор/группа).
