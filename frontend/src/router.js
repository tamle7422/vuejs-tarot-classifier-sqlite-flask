import { createRouter, createWebHistory } from 'vue-router'
import Home from './components/Home.vue'
import History from './components/History.vue'

const routes = [
  { path: '/', name: 'Home', component: Home },
  { path: '/history', name: 'History', component: History }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
