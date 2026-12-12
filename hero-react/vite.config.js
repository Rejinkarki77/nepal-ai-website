import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
// Builds one script and one stylesheet into ../assets with fixed names (the site is static, no bundler elsewhere).
export default defineConfig({
  plugins: [react()],
  build: {
    outDir: "../assets", emptyOutDir: false, cssCodeSplit: false, target: "es2020",
    lib: { entry: "src/main.jsx", formats: ["iife"], name: "NexaHero", fileName: () => "hero.js", cssFileName: "hero" },
  },
  define: { "process.env.NODE_ENV": '"production"' },
});
