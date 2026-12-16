/// <reference types="vitest/config" />
import tailwindcss from '@tailwindcss/vite'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: {
    // In development the API runs separately (`uv run uvicorn app.main:app`).
    proxy: { '/api': 'http://localhost:8000' },
  },
  test: {
    environment: 'jsdom',
    setupFiles: ['./src/test/setup.ts'],
    coverage: {
      provider: 'v8',
      include: ['src/**'],
      // Generated code, test helpers and the entry point (wiring only, no logic).
      exclude: ['src/api/generated.ts', 'src/test/**', 'src/main.tsx'],
      reporter: ['text', 'html'],
    },
  },
})
