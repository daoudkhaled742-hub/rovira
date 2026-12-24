import { defineConfig } from 'astro/config';

export default defineConfig({
  output: 'static',
  // GitHub Pages serves the site from a subfolder. A domain of its own uses "/".
  base: process.env.BASE_PATH || '/',
  trailingSlash: 'always',
  build: { format: 'directory' },
  devToolbar: { enabled: false },
  // Keep scripts in external files so the Content-Security-Policy can forbid inline scripts.
  vite: { build: { assetsInlineLimit: 0 } },
});
