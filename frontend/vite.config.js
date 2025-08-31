import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    open: true
  },
  preview: {
    port: 5173
  },
  // Ensure JSX in .js files is handled (CRA used .js with JSX)
  esbuild: {
    loader: 'jsx',
    include: /src\/.*\.js$/
  },
  optimizeDeps: {
    esbuildOptions: {
      loader: {
        '.js': 'jsx'
      }
    }
  }
});


