<template>
  <LayoutCard>
    <template #header>
      <h2>{{ isEdit ? 'Редактирование задачи' : 'Создание новой задачи' }}</h2>
    </template>

    <form @submit.prevent="submitForm" class="task-form">
      <div class="form-group">
        <label for="title">Заголовок *</label>
        <input
          v-model.trim="form.title"
          type="text"
          id="title"
          placeholder="Введите заголовок задачи"
          required
        />
        <span v-if="errors.title" class="error">{{ errors.title }}</span>
      </div>

      <div class="form-group">
        <label for="description">Описание</label>
        <textarea
          v-model.trim="form.description"
          id="description"
          placeholder="Введите подробное описание"
          rows="5"
        ></textarea>
      </div>

      <div class="form-row">
        <div class="form-group">
          <label for="priority">Приоритет</label>
          <select v-model="form.priority" id="priority">
            <option value="low">Низкий</option>
            <option value="medium">Средний</option>
            <option value="high">Высокий</option>
          </select>
        </div>

        <div class="form-group">
          <label>Категория</label>
          <div class="radio-group">
            <label class="radio-label">
              <input v-model="form.category" type="radio" value="work" />
              Работа
            </label>
            <label class="radio-label">
              <input v-model="form.category" type="radio" value="personal" />
              Личное
            </label>
            <label class="radio-label">
              <input v-model="form.category" type="radio" value="shopping" />
              Покупки
            </label>
            <label class="radio-label">
              <input v-model="form.category" type="radio" value="health" />
              Здоровье
            </label>
          </div>
        </div>
      </div>

      <div class="form-group checkbox-group">
        <label class="checkbox-label">
          <input v-model="form.important" type="checkbox" />
          <span>Отметить как важную</span>
        </label>
      </div>

      <div v-if="errors.submit" class="error-message">
        {{ errors.submit }}
      </div>

      <div class="form-actions">
        <button type="submit" class="btn btn-primary" :disabled="isLoading">
          {{ isLoading ? 'Загрузка...' : (isEdit ? 'Обновить' : 'Создать') }}
        </button>
        <router-link to="/tasks" class="btn btn-secondary">
          Отменить
        </router-link>
      </div>
    </form>
  </LayoutCard>
</template>

<script>
import LayoutCard from './LayoutCard.vue'
import { taskService } from '../services/taskService'

export default {
  name: 'TaskForm',
  components: {
    LayoutCard
  },
  props: {
    taskId: {
      type: [String, Number],
      default: null
    }
  },
  data() {
    return {
      form: {
        title: '',
        description: '',
        priority: 'medium',
        category: 'personal',
        important: false
      },
      errors: {},
      isLoading: false,
      isEdit: false
    }
  },
  async mounted() {
    if (this.taskId) {
      this.isEdit = true
      await this.loadTask()
    }
  },
  methods: {
    async loadTask() {
      try {
        this.isLoading = true
        const response = await taskService.getTask(this.taskId)
        const task = response.data
        this.form = {
          title: task.title,
          description: task.description || '',
          priority: task.priority,
          category: task.category,
          important: task.important
        }
      } catch (error) {
        this.errors.submit = 'Ошибка при загрузке задачи'
        console.error(error)
      } finally {
        this.isLoading = false
      }
    },
    async submitForm() {
      this.errors = {}

      if (!this.form.title.trim()) {
        this.errors.title = 'Заголовок обязателен'
        return
      }

      if (this.form.title.length > 200) {
        this.errors.title = 'Заголовок не должен превышать 200 символов'
        return
      }

      try {
        this.isLoading = true

        if (this.isEdit) {
          await taskService.updateTask(this.taskId, this.form)
        } else {
          await taskService.createTask(this.form)
        }

        this.$router.push('/tasks')
      } catch (error) {
        this.errors.submit = 'Ошибка при сохранении задачи'
        console.error(error)
      } finally {
        this.isLoading = false
      }
    }
  }
}
</script>

<style scoped>
.task-form {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.form-group label {
  font-weight: 600;
  color: #333;
}

.form-group input,
.form-group textarea,
.form-group select {
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 1rem;
  font-family: inherit;
}

.form-group input:focus,
.form-group textarea:focus,
.form-group select:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
}

.radio-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.radio-label,
.checkbox-label {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  cursor: pointer;
  font-weight: normal;
}

.radio-label input,
.checkbox-label input {
  cursor: pointer;
  width: 18px;
  height: 18px;
}

.checkbox-group {
  margin-top: 1rem;
}

.error {
  color: #f44336;
  font-size: 0.85rem;
}

.error-message {
  background-color: #ffebee;
  color: #c62828;
  padding: 1rem;
  border-radius: 4px;
  border-left: 4px solid #f44336;
}

.form-actions {
  display: flex;
  gap: 1rem;
  margin-top: 1rem;
}

.btn {
  padding: 0.75rem 1.5rem;
  border: none;
  border-radius: 4px;
  font-size: 1rem;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.3s ease;
  text-decoration: none;
  display: inline-block;
  text-align: center;
}

.btn-primary {
  background-color: #667eea;
  color: white;
}

.btn-primary:hover:not(:disabled) {
  background-color: #5568d3;
  transform: translateY(-2px);
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-secondary {
  background-color: #e0e0e0;
  color: #333;
}

.btn-secondary:hover {
  background-color: #d0d0d0;
  transform: translateY(-2px);
}

@media (max-width: 768px) {
  .form-row {
    grid-template-columns: 1fr;
    gap: 1rem;
  }

  .form-actions {
    flex-direction: column;
  }

  .btn {
    width: 100%;
  }
}
</style>
