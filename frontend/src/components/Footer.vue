<script setup>
const currentYear = new Date().getFullYear()
</script>

<template>
  <footer class="border-t border-line">
    <div class="mx-auto max-w-6xl px-6 sm:px-8">
      <div class="grid gap-10 py-10 md:grid-cols-12 md:items-end md:py-14">
        <div class="md:col-span-7">
          <p class="font-mono text-[10px] uppercase tracking-[0.16em] text-muted">
            Portfolio · Full-Stack Web Developer
          </p>
          <a
            href="#top"
            class="mt-4 block max-w-xl text-3xl font-semibold leading-tight tracking-tight transition-colors duration-150 ease-out hover:text-accent sm:text-4xl"
          >
            Muhammad Iqbal Nurfalah
          </a>
          <p class="mt-2 text-sm text-muted">Full-Stack Web Developer</p>
        </div>

        <nav class="grid grid-cols-2 gap-8 md:col-span-5 md:justify-self-end" aria-label="Navigasi footer">
          <div>
            <p class="mb-3 font-mono text-[10px] uppercase tracking-[0.14em] text-muted">Navigasi</p>
            <div class="flex flex-col items-start gap-2">
              <a href="#about" class="text-sm text-muted transition-colors duration-150 hover:text-ink">Tentang</a>
              <a href="#projects" class="text-sm text-muted transition-colors duration-150 hover:text-ink">Proyek</a>
              <a href="#contact" class="text-sm text-muted transition-colors duration-150 hover:text-ink">Kontak</a>
            </div>
          </div>
          <div>
            <p class="mb-3 font-mono text-[10px] uppercase tracking-[0.14em] text-muted">Temukan</p>
            <div class="flex flex-col items-start gap-2">
              <a
                href="https://github.com/Nurfalah-0"
                target="_blank"
                rel="noopener noreferrer"
                class="text-sm text-muted transition-colors duration-150 hover:text-ink"
              >
                GitHub <span aria-hidden="true">↗</span>
              </a>
              <a
                href="https://www.instagram.com/iqbal_noerfalah/"
                target="_blank"
                rel="noopener noreferrer"
                class="text-sm text-muted transition-colors duration-150 hover:text-ink"
              >
                Instagram <span aria-hidden="true">↗</span>
              </a>
              <a
                href="https://www.linkedin.com/in/muhammad-iqbal-nurfalah-7b59503a5/"
                target="_blank"
                rel="noopener noreferrer"
                class="text-sm text-muted transition-colors duration-150 hover:text-ink"
              >
                LinkedIn <span aria-hidden="true">↗</span>
              </a>
              <a href="#contact" class="text-sm text-muted transition-colors duration-150 hover:text-ink">
                Mulai percakapan <span aria-hidden="true">↗</span>
              </a>
            </div>
          </div>
        </nav>
      </div>

      <div class="flex flex-col gap-2 border-t border-line py-5 text-xs text-muted sm:flex-row sm:items-center sm:justify-between">
        <p>&copy; {{ currentYear }} Muhammad Iqbal Nurfalah</p>
        <p class="font-mono text-[10px] uppercase tracking-[0.08em]">Vue 3 · Laravel · FastAPI</p>
      </div>
    </div>
  </footer>
</template>
