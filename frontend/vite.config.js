import { defineConfig, transformWithEsbuild } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [
    react(),
    {
      name: 'js-with-jsx',
      enforce: 'pre',
      async transform(code, id) {
        if (id.endsWith('.js') && id.includes('/src/')) {
          return transformWithEsbuild(code, id, { loader: 'jsx', jsx: 'automatic' });
        }
      }
    }
  ],
  server: {
    port: 5173,
    open: true
  },
  preview: {
    port: 5173
  },
  optimizeDeps: {
    entries: ['index.html'],
    include: ['motion-dom'],
    esbuildOptions: {
      loader: {
        '.js': 'jsx'
      }
    }
  }
});
