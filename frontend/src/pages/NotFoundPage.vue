<template>
  <LayoutCard>
    <template #header>
      <h1>404 - Страница не найдена</h1>
    </template>

    <div class="not-found-content">
      <p class="big-emoji">😕</p>
      <p>Извините, запрошенная страница не существует.</p>
      <router-link to="/" class="btn-home">
        Вернуться на главную
      </router-link>
    </div>
  </LayoutCard>
</template>

<script>
import LayoutCard from '../components/LayoutCard.vue'

export default {
  name: 'NotFoundPage',
  components: {
    LayoutCard
  }
}
</script>

<style scoped>
.not-found-content {
  text-align: center;
  padding: 2rem;
}

.big-emoji {
  font-size: 3rem;
  margin-bottom: 1rem;
}

.not-found-content p {
  color: #666;
  margin-bottom: 2rem;
}

.btn-home {
  display: inline-block;
  background-color: #667eea;
  color: white;
  padding: 0.8rem 2rem;
  border-radius: 4px;
  text-decoration: none;
  font-weight: 600;
  transition: all 0.3s ease;
}

.btn-home:hover {
  background-color: #5568d3;
  transform: translateY(-2px);
}
</style>
