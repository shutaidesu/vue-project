<template>
  <footer class="footer">
    <div class="footer-content">
      <p>&copy; 2024 Приложение для управления задачами. Все права защищены.</p>
      <p>Создано с ❤️ на Vue 3 и FastAPI</p>
    </div>
  </footer>
</template>

<script>
export default {
  name: 'AppFooter'
}
</script>

<style scoped>
.footer {
  background-color: #333;
  color: white;
  text-align: center;
  padding: 2rem 1rem;
  margin-top: auto;
  border-top: 1px solid #444;
}

.footer-content {
  max-width: 1200px;
  margin: 0 auto;
}

.footer-content p {
  margin: 0.5rem 0;
  font-size: 0.9rem;
}
</style>
