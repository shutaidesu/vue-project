<template>
  <div class="task-list">
    <LayoutCard>
      <template #header>
        <h2>Список задач</h2>
      </template>

      <div class="filters-section">
        <div class="filter-group">
          <label for="status-filter">Статус:</label>
          <select v-model="statusFilter" id="status-filter">
            <option value="">Все</option>
            <option value="completed">Выполненные</option>
            <option value="pending">Невыполненные</option>
          </select>
        </div>

        <div class="filter-group">
          <label for="sort">Сортировка:</label>
          <select v-model="sortBy" id="sort">
            <option value="date">По дате добавления</option>
            <option value="title">По алфавиту</option>
            <option value="priority">По приоритету</option>
          </select>
        </div>
      </div>

      <div v-if="filteredAndSortedTasks.length === 0" class="empty-state">
        <p>📭 Нет задач</p>
        <router-link to="/tasks/new" class="btn-create">Создать первую задачу</router-link>
      </div>

      <div v-else class="tasks-container">
        <TaskItem
          v-for="task in filteredAndSortedTasks"
          :key="task.id"
          :task="task"
          @update-status="updateTaskStatus(task.id, $event)"
          @delete="deleteTask(task.id)"
        />
      </div>
    </LayoutCard>
  </div>
</template>

<script>
import TaskItem from './TaskItem.vue'
import LayoutCard from './LayoutCard.vue'
import { taskService } from '../services/taskService'

export default {
  name: 'TaskList',
  components: {
    TaskItem,
    LayoutCard
  },
  props: {
    tasks: {
      type: Array,
      required: true
    }
  },
  emits: ['update-status', 'delete', 'refresh'],
  data() {
    return {
      statusFilter: '',
      sortBy: 'date'
    }
  },
  computed: {
    filteredTasks() {
      return this.tasks.filter(task => {
        if (this.statusFilter === 'completed') {
          return task.completed
        } else if (this.statusFilter === 'pending') {
          return !task.completed
        }
        return true
      })
    },
    filteredAndSortedTasks() {
      const tasks = [...this.filteredTasks]
      
      if (this.sortBy === 'date') {
        tasks.sort((a, b) => new Date(b.createdAt) - new Date(a.createdAt))
      } else if (this.sortBy === 'title') {
        tasks.sort((a, b) => a.title.localeCompare(b.title, 'ru'))
      } else if (this.sortBy === 'priority') {
        const priorityOrder = { high: 0, medium: 1, low: 2 }
        tasks.sort((a, b) => priorityOrder[a.priority] - priorityOrder[b.priority])
      }
      
      return tasks
    }
  },
  methods: {
    updateTaskStatus(id, completed) {
      this.$emit('update-status', { id, completed })
    },
    deleteTask(id) {
      this.$emit('delete', id)
    }
  }
}
</script>

<style scoped>
.task-list {
  width: 100%;
}

.filters-section {
  display: flex;
  gap: 2rem;
  margin-bottom: 2rem;
  flex-wrap: wrap;
}

.filter-group {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.filter-group label {
  font-weight: 600;
  white-space: nowrap;
}

.filter-group select {
  padding: 0.5rem 1rem;
  border: 1px solid #ddd;
  border-radius: 4px;
}

.empty-state {
  text-align: center;
  padding: 3rem 2rem;
  color: #999;
}

.empty-state p {
  font-size: 1.5rem;
  margin-bottom: 1rem;
}

.btn-create {
  display: inline-block;
  background-color: #667eea;
  color: white;
  padding: 0.7rem 1.5rem;
  border-radius: 4px;
  text-decoration: none;
  font-weight: 600;
  transition: all 0.3s ease;
}

.btn-create:hover {
  background-color: #5568d3;
  transform: translateY(-2px);
}

.tasks-container {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

@media (max-width: 768px) {
  .filters-section {
    flex-direction: column;
    gap: 1rem;
  }

  .filter-group {
    width: 100%;
  }
}
</style>
