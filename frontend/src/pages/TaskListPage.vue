<template>
  <div class="task-list-page">
    <TaskList
      :tasks="tasks"
      @update-status="handleUpdateStatus"
      @delete="handleDelete"
    />
  </div>
</template>

<script>
import TaskList from '../components/TaskList.vue'
import { taskService } from '../services/taskService'

export default {
  name: 'TaskListPage',
  components: {
    TaskList
  },
  data() {
    return {
      tasks: [],
      isLoading: false,
      error: null
    }
  },
  async mounted() {
    await this.loadTasks()
  },
  methods: {
    async loadTasks() {
      try {
        this.isLoading = true
        const response = await taskService.getTasks()
        this.tasks = response.data
      } catch (error) {
        this.error = 'Ошибка при загрузке задач'
        console.error(error)
      } finally {
        this.isLoading = false
      }
    },
    async handleUpdateStatus({ id, completed }) {
      try {
        await taskService.updateTaskStatus(id, completed)
        await this.loadTasks()
      } catch (error) {
        console.error('Ошибка при обновлении статуса:', error)
      }
    },
    async handleDelete(id) {
      try {
        await taskService.deleteTask(id)
        await this.loadTasks()
      } catch (error) {
        console.error('Ошибка при удалении задачи:', error)
      }
    }
  }
}
</script>

<style scoped>
.task-list-page {
  width: 100%;
}
</style>
