import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import tailwindcss from '@tailwindcss/vite';
import { VitePWA } from 'vite-plugin-pwa';
export default defineConfig({base:'./',plugins:[react(),tailwindcss(),VitePWA({registerType:'prompt',includeAssets:['icons/icon-192.png','icons/icon-512.png'],manifest:{name:'Citizenship Trainer',short_name:'Civics Trainer',description:'Study the 2025 US civics test',start_url:'./',scope:'./',display:'standalone',theme_color:'#173b59',background_color:'#f5f7fa',icons:[{src:'icons/icon-192.png',sizes:'192x192',type:'image/png'},{src:'icons/icon-512.png',sizes:'512x512',type:'image/png'},{src:'icons/maskable-512.png',sizes:'512x512',type:'image/png',purpose:'maskable'}]},workbox:{globPatterns:['**/*.{js,css,html,json,png,svg,webmanifest}'],cleanupOutdatedCaches:true}})]});
