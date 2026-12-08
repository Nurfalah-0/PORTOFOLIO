<script setup>
const skills = [
  { category: 'Frontend', items: ['Vue 3', 'React', 'Next.js', 'JavaScript', 'TypeScript'] },
  { category: 'Backend & API', items: ['Laravel', 'Django', 'FastAPI', 'PHP', 'Python'] },
  { category: 'Database', items: ['MySQL', 'Redis', 'Firebase'] },
  { category: 'Tools & deployment', items: ['Docker', 'Vercel', 'Vite'] },
]
</script>

<template>
  <section id="skills" class="border-b border-line">
    <div class="mx-auto grid max-w-6xl gap-8 px-6 py-16 sm:px-8 md:grid-cols-12 md:gap-10 md:py-20">
      <div class="md:col-span-4">
        <p class="font-mono text-xs uppercase tracking-[0.14em] text-muted">02 / Tech stack</p>
        <h2 class="mt-4 text-3xl font-medium tracking-tight sm:text-4xl">Teknologi yang saya gunakan.</h2>
        <p class="mt-4 max-w-sm text-sm leading-6 text-muted">
          Bahasa, framework, database, dan tools yang digunakan di berbagai proyek.
        </p>
      </div>
      <div class="grid gap-3 sm:grid-cols-2 md:col-span-8">
        <article
          v-for="group in skills"
          :key="group.category"
          class="rounded-lg border border-line bg-white/60 p-5 transition-colors duration-150 hover:border-accent/50"
        >
          <h3 class="font-mono text-[11px] uppercase tracking-[0.12em] text-muted">{{ group.category }}</h3>
          <ul class="mt-4 flex flex-wrap gap-2">
            <li
              v-for="item in group.items"
              :key="item"
              class="rounded-md border border-line bg-paper px-2.5 py-1.5 text-xs font-medium"
            >
              {{ item }}
            </li>
          </ul>
        </article>
      </div>
    </div>
  </section>
</template>
