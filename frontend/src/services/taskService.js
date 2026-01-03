import axios from 'axios'

const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  headers: {
    'Content-Type': 'application/json'
  }
})

export const taskService = {
  getTasks() {
    return api.get('/tasks')
  },

  getTask(id) {
    return api.get(`/tasks/${id}`)
  },

  createTask(data) {
    return api.post('/tasks', data)
  },

  updateTask(id, data) {
    return api.put(`/tasks/${id}`, data)
  },

  deleteTask(id) {
    return api.delete(`/tasks/${id}`)
  },

  updateTaskStatus(id, completed) {
    return api.put(`/tasks/${id}`, { completed })
  }
}

export default api
