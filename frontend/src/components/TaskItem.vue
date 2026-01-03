<template>
  <LayoutCard>
    <template #header>
      <h2>{{ task.title }}</h2>
    </template>

    <div class="task-item">
      <div class="task-info">
        <p class="description">{{ task.description }}</p>
        <div class="meta">
          <span class="badge" :class="`priority-${task.priority}`">
            Приоритет: {{ task.priority }}
          </span>
          <span class="badge category">
            Категория: {{ task.category }}
          </span>
          <span v-if="task.important" class="badge important">⭐ Важно</span>
          <span class="badge" :class="{ completed: task.completed, pending: !task.completed }">
            {{ task.completed ? '✓ Выполнено' : '◯ В процессе' }}
          </span>
        </div>
      </div>
    </div>

    <template #footer>
      <button class="btn-toggle" @click="toggleStatus">
        {{ task.completed ? 'Отметить как невыполненную' : 'Отметить как выполненную' }}
      </button>
      <router-link :to="`/tasks/${task.id}/edit`" class="btn btn-edit">
        Редактировать
      </router-link>
      <button class="btn btn-delete" @click="deleteTask">
        Удалить
      </button>
    </template>
  </LayoutCard>
</template>

<script>
import LayoutCard from './LayoutCard.vue'

export default {
  name: 'TaskItem',
  components: {
    LayoutCard
  },
  props: {
    task: {
      type: Object,
      required: true
    }
  },
  emits: ['update-status', 'delete'],
  methods: {
    toggleStatus() {
      this.$emit('update-status', !this.task.completed)
    },
    deleteTask() {
      if (confirm('Вы уверены, что хотите удалить эту задачу?')) {
        this.$emit('delete')
      }
    }
  }
}
</script>

<style scoped>
.task-item {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 1rem;
}

.task-info {
  flex: 1;
}

.description {
  margin: 0 0 1rem 0;
  color: #666;
  line-height: 1.6;
}

.meta {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.badge {
  display: inline-block;
  padding: 0.3rem 0.8rem;
  border-radius: 20px;
  font-size: 0.85rem;
  font-weight: 500;
}

.priority-high {
  background-color: #fee;
  color: #c33;
}

.priority-medium {
  background-color: #ffecc3;
  color: #b8860b;
}

.priority-low {
  background-color: #e3f2fd;
  color: #1976d2;
}

.category {
  background-color: #f0f0f0;
  color: #666;
}

.important {
  background-color: #fff8e1;
  color: #f57f17;
  animation: pulse 1.5s ease-in-out infinite;
}

.completed {
  background-color: #e8f5e9;
  color: #2e7d32;
}

.pending {
  background-color: #fff3e0;
  color: #e65100;
}

.btn-toggle,
.btn {
  padding: 0.6rem 1.2rem;
  border: none;
  border-radius: 4px;
  font-size: 0.9rem;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-toggle {
  background-color: #667eea;
  color: white;
}

.btn-toggle:hover {
  background-color: #5568d3;
}

.btn-edit {
  background-color: #4caf50;
  color: white;
  text-decoration: none;
  display: inline-block;
}

.btn-edit:hover {
  background-color: #45a049;
}

.btn-delete {
  background-color: #f44336;
  color: white;
}

.btn-delete:hover {
  background-color: #da190b;
}

@keyframes pulse {
  0%, 100% {
    opacity: 1;
  }
  50% {
    opacity: 0.7;
  }
}

@media (max-width: 768px) {
  .task-item {
    flex-direction: column;
  }

  .meta {
    margin-bottom: 1rem;
  }
}
</style>
