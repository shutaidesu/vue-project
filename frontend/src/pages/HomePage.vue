<template>
  <div class="home-page">
    <LayoutCard>
      <template #header>
        <h1>Добро пожаловать! 👋</h1>
      </template>

      <div class="welcome-content">
        <p>Это приложение для управления вашими задачами и проектами.</p>
        <p>Организуйте свою работу, установите приоритеты и отслеживайте прогресс.</p>

        <div class="features">
          <div class="feature">
            <span class="icon">📝</span>
            <h3>Создавайте задачи</h3>
            <p>Быстро создавайте новые задачи с описанием, приоритетом и категорией</p>
          </div>

          <div class="feature">
            <span class="icon">🎯</span>
            <h3>Фильтруйте и сортируйте</h3>
            <p>Находите нужные задачи по статусу, дате или алфавиту</p>
          </div>

          <div class="feature">
            <span class="icon">✅</span>
            <h3>Отслеживайте прогресс</h3>
            <p>Отмечайте выполненные задачи и видите ваш прогресс</p>
          </div>

          <div class="feature">
            <span class="icon">⭐</span>
            <h3>Приоритизация</h3>
            <p>Установите приоритеты для важных задач</p>
          </div>
        </div>

        <div class="cta-section">
          <h2>Готовы начать?</h2>
          <router-link to="/tasks" class="btn-large">
            Перейти к задачам
          </router-link>
        </div>
      </div>
    </LayoutCard>
  </div>
</template>

<script>
import LayoutCard from '../components/LayoutCard.vue'

export default {
  name: 'HomePage',
  components: {
    LayoutCard
  }
}
</script>

<style scoped>
.home-page {
  width: 100%;
}

.welcome-content {
  text-align: center;
}

.welcome-content > p {
  font-size: 1.1rem;
  color: #666;
  margin-bottom: 1rem;
  line-height: 1.6;
}

.features {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 2rem;
  margin: 3rem 0;
}

.feature {
  padding: 2rem;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  border-radius: 8px;
  transition: all 0.3s ease;
}

.feature:hover {
  transform: translateY(-8px);
  box-shadow: 0 8px 16px rgba(0, 0, 0, 0.1);
}

.feature .icon {
  font-size: 2.5rem;
  display: block;
  margin-bottom: 1rem;
}

.feature h3 {
  margin: 0.5rem 0;
  font-size: 1.1rem;
}

.feature p {
  color: #666;
  font-size: 0.9rem;
  margin: 0;
}

.cta-section {
  margin-top: 3rem;
  padding-top: 2rem;
  border-top: 1px solid #eee;
}

.cta-section h2 {
  margin-bottom: 1.5rem;
}

.btn-large {
  display: inline-block;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 1rem 2.5rem;
  border-radius: 50px;
  text-decoration: none;
  font-weight: 600;
  font-size: 1.1rem;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
}

.btn-large:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
}

@media (max-width: 768px) {
  .features {
    grid-template-columns: 1fr;
    gap: 1.5rem;
  }

  .feature {
    padding: 1.5rem;
  }
}
</style>
