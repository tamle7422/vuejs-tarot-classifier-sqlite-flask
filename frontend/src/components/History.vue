<template>
  <section class="card">
    <h2>Prediction history</h2>
    <p class="muted">Recent predictions are shown below.</p>

    <div v-if="items.length" class="table-wrap">
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Input</th>
            <th>Predicted card</th>
            <th>Confidence</th>
            <th>Timestamp (UTC)</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="item in items" :key="item.id">
            <td>{{ item.id }}</td>
            <td>{{ item.input_text }}</td>
            <td>{{ item.predicted_card }}</td>
            <td>
              <span v-if="item.probability !== null && item.probability !== undefined">
                {{ (item.probability * 100).toFixed(1) }}%
              </span>
              <span v-else>—</span>
            </td>
            <td>{{ item.created_at }}</td>
          </tr>
        </tbody>
      </table>
    </div>

    <p v-else class="muted">No history data yet.</p>

    <div class="nav">
      <router-link to="/" class="link">Go to Predict</router-link>
    </div>
  </section>
</template>

<script setup>
import axios from 'axios'
import { ref, onMounted } from 'vue'

const API_BASE = import.meta.env.VITE_API_BASE
const items = ref([])
const loading = ref(false)

async function fetchHistory() {
  loading.value = true
  try {
    const { data } = await axios.get(`${API_BASE}/history`)
    items.value = data.items || []
  } catch (err) {
    console.error(err)
    items.value = []
  } finally {
    loading.value = false
  }
}

// Automatically fetch when component mounts
onMounted(() => {
  fetchHistory()
})
</script>

<style scoped>
.card {
  background: var(--card);
  border: 1px solid #1f2937;
  border-radius: 12px;
  padding: 18px;
}
.muted { color: var(--muted); }
.table-wrap { margin-top: 12px; overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
th, td { padding: 8px; border-bottom: 1px solid #1f2937; text-align: left; }
.nav { margin-top: 16px; }
.link { color: var(--accent2); text-decoration: none; }
</style>
