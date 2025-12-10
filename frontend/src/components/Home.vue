<template>
  <section class="card">
    <h2>Predict tarot card from keywords or text</h2>
    <p class="muted">
      Enter keywords or a short description. We’ll predict the most likely tarot card and save it with a timestamp.
    </p>

    <form @submit.prevent="onSubmit" class="form">
      <label for="text">Text or keywords</label>
      <textarea
        id="text"
        v-model.trim="text"
        rows="5"
        placeholder="e.g. new beginnings adventure leap of faith"
        required
      ></textarea>

      <div class="actions">
        <button type="submit" :disabled="loading">
          {{ loading ? 'Predicting...' : 'Predict card' }}
        </button>
        <button type="button" class="secondary" @click="clear">
          Clear
        </button>
      </div>
    </form>

    <div v-if="result" class="result">
      <h3>Prediction</h3>
      <p><strong>Card:</strong> {{ result.predicted_card }}</p>
      <p v-if="result.probability !== null && result.probability !== undefined">
        <strong>Confidence:</strong> {{ (result.probability * 100).toFixed(1) }}%
      </p>
      <p><strong>Timestamp (UTC):</strong> {{ result.created_at }}</p>
    </div>
  </section>
</template>

<script setup>
import axios from 'axios'
const API_BASE = import.meta.env.VITE_API_BASE

import { ref } from 'vue'

const text = ref('')
const loading = ref(false)
const result = ref(null)
const errorMsg = ref('')

async function onSubmit() {
  errorMsg.value = ''
  result.value = null
  if (!text.value) {
    errorMsg.value = 'Please enter some text.'
    return
  }
  loading.value = true
  try {
    const { data } = await axios.post(`${API_BASE}/predict`, { text: text.value })
    result.value = data
  } catch (err) {
    errorMsg.value = err?.response?.data?.error || 'Prediction failed.'
  } finally {
    loading.value = false
  }
}

function clear() {
  text.value = ''
  result.value = null
  errorMsg.value = ''
}
</script>

<style scoped>
.card {
  background: var(--card);
  border: 1px solid #1f2937;
  border-radius: 12px;
  padding: 18px;
}
.muted {
  color: var(--muted);
}
.form {
  display: grid;
  gap: 10px;
  margin-top: 12px;
}
textarea {
  width: 100%;
  padding: 12px;
  border-radius: 8px;
  border: 1px solid #334155;
  background: #0b1220;
  color: var(--text);
  resize: vertical;
}
.actions {
  display: flex;
  gap: 12px;
  margin-top: 8px;
}
button {
  padding: 10px 16px;
  border: none;
  border-radius: 8px;
  background: var(--accent);
  color: #04210a;
  font-weight: 700;
  cursor: pointer;
}
button.secondary {
  background: #374151;
  color: var(--text);
}
.result {
  margin-top: 16px;
  padding-top: 12px;
  border-top: 1px dashed #334155;
}
</style>
