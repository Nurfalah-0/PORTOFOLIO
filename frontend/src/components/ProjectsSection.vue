<script setup>
import { onMounted, ref } from 'vue'
import api from '../api'

const projects = ref([])
const loading = ref(true)
const error = ref('')
let latestRequest = 0

async function fetchProjects() {
  const requestId = ++latestRequest
  loading.value = true
  error.value = ''

  try {
    const result = await api.getProjects()

    if (requestId === latestRequest) {
      projects.value = result
    }
  } catch {
    if (requestId === latestRequest) {
      error.value = 'Proyek belum dapat dimuat. Coba lagi sebentar lagi.'
    }
  } finally {
    if (requestId === latestRequest) {
      loading.value = false
    }
  }
}

onMounted(fetchProjects)
</script>

<template>
  <section id="projects" class="border-b border-line">
    <div class="mx-auto max-w-6xl px-6 py-16 sm:px-8 md:py-20">
      <div class="grid gap-8 md:grid-cols-12 md:items-end">
        <div class="md:col-span-7">
          <p class="font-mono text-xs uppercase tracking-[0.14em] text-muted">03 / Proyek terpilih</p>
          <h2 class="mt-4 text-3xl font-medium tracking-tight sm:text-4xl">Proyek lintas stack.</h2>
        </div>
        <p class="max-w-sm text-sm leading-6 text-muted md:col-span-4 md:col-start-9">
          Empat proyek di bidang pendidikan, nutrisi, dan perpustakaan. Tiap kartu merangkum kontribusi, solusi, teknologi, dan tautan proyek.
        </p>
      </div>

      <p v-if="loading" class="py-12 text-sm text-muted" role="status">Memuat proyek…</p>
      <p v-else-if="error" class="py-12 text-sm text-accent" role="alert">{{ error }}</p>
      <p v-else-if="projects.length === 0" class="py-12 text-sm text-muted">Belum ada proyek pada kategori ini.</p>

      <div v-else class="mt-10 grid grid-cols-1 gap-4 lg:grid-cols-2">
        <article
          v-for="(project, index) in projects"
          :key="project.id"
          class="flex min-w-0 flex-col rounded-lg border border-line bg-white/60 p-5 transition-colors duration-150 hover:border-accent/50 sm:p-6"
        >
          <div class="flex items-center justify-between gap-3">
            <p class="font-mono text-[10px] uppercase tracking-[0.14em] text-muted">
              Proyek / {{ String(index + 1).padStart(2, '0') }}
            </p>
            <span
              v-if="project.featured"
              class="shrink-0 rounded-full border border-accent/30 bg-accent/5 px-2.5 py-1 font-mono text-[9px] uppercase tracking-[0.1em] text-accent"
            >
              Pilihan
            </span>
          </div>
          <h3 class="mt-4 text-xl font-medium tracking-tight sm:text-2xl">
            <a
              v-if="project.github_url"
              :href="project.github_url"
              target="_blank"
              rel="noopener noreferrer"
              :aria-label="`Lihat repository GitHub ${project.title}`"
              class="transition-colors duration-150 hover:text-accent focus-visible:underline"
            >
              {{ project.title }} <span aria-hidden="true">↗</span>
            </a>
            <span v-else>{{ project.title }}</span>
          </h3>
          <p class="mt-1 font-mono text-[10px] leading-5 text-accent">{{ project.context }}</p>
          <p class="mt-4 text-sm leading-6 text-muted">{{ project.description }}</p>

          <div class="mt-4 border-y border-line py-3">
            <p class="font-mono text-[10px] uppercase tracking-[0.12em] text-muted">Peran</p>
            <p class="mt-1 text-xs font-medium">{{ project.role }}</p>
          </div>

          <dl class="grid flex-1 gap-4 py-4 sm:grid-cols-2 sm:gap-5">
            <div>
              <dt class="font-mono text-[10px] uppercase tracking-[0.12em] text-muted">Masalah</dt>
              <dd class="mt-1 text-xs leading-5 text-muted">{{ project.problem }}</dd>
            </div>
            <div>
              <dt class="font-mono text-[10px] uppercase tracking-[0.12em] text-muted">Solusi</dt>
              <dd class="mt-1 text-xs leading-5 text-muted">{{ project.solution }}</dd>
            </div>
          </dl>

          <div class="border-t border-line pt-4">
            <p class="font-mono text-[10px] uppercase tracking-[0.12em] text-muted">Tech stack</p>
            <ul class="mt-3 flex flex-wrap gap-2" :aria-label="`Teknologi ${project.title}`">
              <li
                v-for="tech in project.tech_stack"
                :key="tech"
                class="rounded-md border border-line bg-paper px-2 py-1 font-mono text-[10px] text-muted"
              >
                {{ tech }}
              </li>
            </ul>
          </div>

          <div v-if="project.github_url || project.live_url" class="mt-5 flex flex-wrap gap-3">
            <a
              v-if="project.live_url"
              :href="project.live_url"
              target="_blank"
              rel="noopener noreferrer"
              class="inline-flex min-h-10 items-center gap-2 rounded-md border border-line px-3 py-2 text-xs font-medium transition-colors duration-150 ease-out hover:border-accent hover:text-accent"
            >
              Demo <span aria-hidden="true">↗</span>
            </a>
            <a
              v-if="project.github_url"
              :href="project.github_url"
              target="_blank"
              rel="noopener noreferrer"
              class="inline-flex min-h-10 items-center gap-2 rounded-md border border-ink bg-ink px-3 py-2 text-xs font-medium text-paper transition-colors duration-150 ease-out hover:border-accent hover:bg-accent"
            >
              Kode sumber <span aria-hidden="true">↗</span>
            </a>
          </div>
        </article>
      </div>
    </div>
  </section>
</template>
