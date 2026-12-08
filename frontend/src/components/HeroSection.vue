<script setup>
const focusAreas = [
  { label: 'Frontend', detail: 'Vue · React · Next.js' },
  { label: 'Backend & API', detail: 'Laravel · Django · FastAPI' },
  { label: 'Database', detail: 'MySQL · Redis · Firebase' },
]
</script>

<template>
  <section id="top" class="border-b border-line">
    <div class="mx-auto grid max-w-6xl gap-10 px-6 pb-16 pt-12 sm:px-8 md:min-h-[590px] md:grid-cols-12 md:items-center md:gap-10 md:pb-20 md:pt-16 lg:gap-14">
      <div class="md:col-span-7">
        <p class="mb-7 font-mono text-xs uppercase tracking-[0.16em] text-muted">
          Muhammad Iqbal Nurfalah
          <span class="mt-2 block text-[10px] tracking-[0.18em] text-accent">
            <span class="mr-2 text-line" aria-hidden="true">/</span>Full-Stack Web Developer
          </span>
        </p>
        <h1 class="max-w-3xl text-5xl font-semibold leading-[1.04] tracking-tight sm:text-6xl md:text-7xl">
          Dari sistem akademik <span class="text-muted">hingga aplikasi nutrisi.</span>
        </h1>
        <p class="mt-7 max-w-xl text-base leading-7 text-muted sm:text-lg sm:leading-8">
          Saya membangun aplikasi web untuk merapikan alur kerja—dari sistem akademik dan perpustakaan hingga layanan informasi nutrisi.
        </p>
        <div class="mt-9 flex flex-wrap items-center gap-x-7 gap-y-4">
          <a
            href="#projects"
            class="inline-flex items-center gap-2 border-b border-ink pb-1.5 text-sm font-medium transition-colors duration-150 ease-out hover:border-accent hover:text-accent"
          >
            Lihat proyek <span aria-hidden="true">↓</span>
          </a>
          <a
            href="#contact"
            class="text-sm text-muted transition-colors duration-150 ease-out hover:text-ink"
          >
            Hubungi saya <span aria-hidden="true">↗</span>
          </a>
        </div>
      </div>

      <aside class="md:col-span-5 md:justify-self-end" aria-label="Profil dan area kerja">
        <div class="grid grid-cols-[minmax(0,180px)_1fr] gap-5 sm:grid-cols-[minmax(0,220px)_1fr] md:block md:w-[280px] lg:w-[300px]">
          <div>
            <figure class="overflow-hidden rounded-lg border border-line bg-panel">
              <img
                src="/images/profile.jpg"
                alt="Foto Muhammad Iqbal Nurfalah"
                class="aspect-[4/5] w-full object-cover"
              />
            </figure>
            <div class="mt-4 flex items-center gap-4" aria-label="Media sosial">
              <a
                href="https://www.instagram.com/iqbal_noerfalah/"
                target="_blank"
                rel="noopener noreferrer"
                aria-label="Instagram (buka di tab baru)"
                class="text-muted transition-colors duration-150 ease-out hover:text-accent"
              >
                <svg class="h-[18px] w-[18px]" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">
                  <rect x="3.5" y="3.5" width="17" height="17" rx="5" />
                  <circle cx="12" cy="12" r="4" />
                  <circle cx="17.8" cy="6.5" r="1" fill="currentColor" stroke="none" />
                </svg>
              </a>
              <a
                href="https://www.linkedin.com/in/muhammad-iqbal-nurfalah-7b59503a5/"
                target="_blank"
                rel="noopener noreferrer"
                aria-label="LinkedIn (buka di tab baru)"
                class="text-muted transition-colors duration-150 ease-out hover:text-accent"
              >
                <svg class="h-[18px] w-[18px]" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
                  <path d="M5.2 3.5a1.8 1.8 0 1 0 0 3.6 1.8 1.8 0 0 0 0-3.6ZM3.7 8.5h3v11h-3v-11Zm5 0h2.9V10h.1c.4-.8 1.5-1.8 3.2-1.8 3.4 0 4 2.2 4 5.1v6.2h-3v-5.5c0-1.3 0-3-1.9-3s-2.2 1.4-2.2 2.9v5.6h-3v-11Z" />
                </svg>
              </a>
            </div>
          </div>

          <div class="border-t border-line pt-4 md:mt-5 md:grid md:grid-cols-3 md:gap-3">
            <div
              v-for="area in focusAreas"
              :key="area.label"
              class="border-t border-line py-3 first:border-t-0 md:border-l md:border-t-0 md:px-3 md:py-0 md:first:border-l-0 md:first:px-0"
            >
              <p class="text-xs font-medium">{{ area.label }}</p>
              <p class="mt-1 font-mono text-[9px] leading-4 text-muted">{{ area.detail }}</p>
            </div>
          </div>
        </div>
      </aside>
    </div>
  </section>
</template>
