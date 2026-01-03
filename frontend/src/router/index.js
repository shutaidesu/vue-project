import { createRouter, createWebHistory } from 'vue-router'
import HomePage from '../pages/HomePage.vue'
import TaskListPage from '../pages/TaskListPage.vue'
import CreateTaskPage from '../pages/CreateTaskPage.vue'
import EditTaskPage from '../pages/EditTaskPage.vue'
import NotFoundPage from '../pages/NotFoundPage.vue'

const routes = [
  {
    path: '/',
    name: 'home',
    component: HomePage
  },
  {
    path: '/tasks',
    name: 'tasks',
    component: TaskListPage
  },
  {
    path: '/tasks/new',
    name: 'createTask',
    component: CreateTaskPage
  },
  {
    path: '/tasks/:id/edit',
    name: 'editTask',
    component: EditTaskPage
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'notFound',
    component: NotFoundPage
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
