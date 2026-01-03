<template>
  <TaskForm :task-id="taskId" />
</template>

<script>
import TaskForm from '../components/TaskForm.vue'

export default {
  name: 'EditTaskPage',
  components: {
    TaskForm
  },
  computed: {
    taskId() {
      return this.$route.params.id
    }
  }
}
</script>
