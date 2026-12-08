import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '/api',
  timeout: 10000,
  headers: { 'Content-Type': 'application/json' },
})

export default {
  async getHealth() {
    const { data } = await api.get('/health')
    return data
  },
  async getProjects(params = {}) {
    const { data } = await api.get('/projects', { params })
    return data
  },
  async submitContact(form) {
    const { data } = await api.post('/contact', form)
    return data
  },
}
