<template>
  <nav class="nav">
    <div class="brand" @click="$router.push('/')">Tarot Classifier</div>
    <ul class="links">
      <li><router-link to="/">Predict</router-link></li>
      <li><router-link to="/history">History</router-link></li>
    </ul>
  </nav>
</template>

<script setup>
</script>

<style scoped>
.nav {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 14px 18px;
  background: var(--card);
  border-bottom: 1px solid #1f2937;
}
.brand {
  font-weight: 700;
  cursor: pointer;
}
.links {
  display: flex;
  gap: 16px;
  list-style: none;
  padding: 0;
  margin: 0;
}
a {
  color: var(--text);
  text-decoration: none;
}
a.router-link-active {
  color: var(--accent2);
}
</style>
