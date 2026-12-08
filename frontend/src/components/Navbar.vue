<script setup>
import { ref } from 'vue'

const isOpen = ref(false)
const navLinks = [
  { href: '#about', label: 'Tentang' },
  { href: '#skills', label: 'Keahlian' },
  { href: '#projects', label: 'Proyek' },
]
</script>

<template>
  <header class="sticky top-0 z-50 border-b border-line bg-paper/95 backdrop-blur">
    <nav class="relative mx-auto flex max-w-6xl items-center justify-between px-6 py-4 sm:px-8" aria-label="Navigasi utama">
      <a href="#top" class="text-sm font-semibold tracking-tight">
        IQBAL NURFALAH <span class="ml-1 font-mono text-[10px] font-normal tracking-normal text-muted">/ DEV</span>
      </a>

      <button
        type="button"
        class="grid h-10 w-10 place-items-center text-ink md:hidden"
        :aria-expanded="isOpen"
        aria-controls="primary-navigation"
        :aria-label="isOpen ? 'Tutup menu' : 'Buka menu'"
        @click="isOpen = !isOpen"
      >
        <svg class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" :d="isOpen ? 'M6 6l12 12M18 6L6 18' : 'M4 7h16M4 12h16M4 17h16'" />
        </svg>
      </button>

      <div
        id="primary-navigation"
        :class="isOpen
          ? 'absolute left-0 right-0 top-full flex flex-col gap-5 border-b border-line bg-paper px-6 py-5 sm:px-8 md:static md:flex-row md:items-center md:gap-8 md:border-0 md:bg-transparent md:p-0'
          : 'hidden md:flex md:items-center md:gap-8'"
      >
        <a
          v-for="link in navLinks"
          :key="link.href"
          :href="link.href"
          class="text-sm text-muted transition-colors duration-150 ease-out hover:text-ink"
          @click="isOpen = false"
        >
          {{ link.label }}
        </a>
        <a
          href="https://github.com/Nurfalah-0"
          target="_blank"
          rel="noopener noreferrer"
          class="text-sm text-muted transition-colors duration-150 ease-out hover:text-ink"
        >
          GitHub <span aria-hidden="true">↗</span>
        </a>
        <a href="#contact" class="w-fit border-b border-accent pb-1 text-sm text-accent transition-colors duration-150 ease-out hover:border-ink hover:text-ink">
          Mulai percakapan <span aria-hidden="true">↗</span>
        </a>
      </div>
    </nav>
  </header>
</template>
