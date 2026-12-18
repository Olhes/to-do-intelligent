import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "./features/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        // Colores P3 con fallback directo a tus hexadecimales
        'urgent-important': 'color(display-p3 0.86 0.08 0.24) / #DC143C',
        'important-noturgent': 'color(display-p3 0.0 0.28 0.67) / #0047AB',
        'urgent-notimportant': 'color(display-p3 0.31 0.78 0.47) / #50C878',
        'noturgent-notimportant': 'color(display-p3 1.0 0.94 0.0) / #FFEF00',
        'parchment': '#F4E4BC',
      },
      boxShadow: {
        // Efecto de capa de resina cristalina de MacBook
        'resin': '0 20px 40px rgba(0, 0, 0, 0.25), inset 0 2px 6px rgba(255, 255, 255, 0.7), inset 0 -4px 10px rgba(0, 0, 0, 0.2)',
        // Elevación 3D para los sectores activos de la rueda de control
        'wheel-pop': 'inset 0 0 20px rgba(0, 224, 255, 0.6), 0 10px 25px rgba(0, 0, 0, 0.4)',
        // Sombra suave para las notas de pergamino
        'note': '0 10px 20px rgba(0, 0, 0, 0.25)',
      },
      animation: {
        'glow': 'glow 3s ease-in-out infinite alternate',
        'float': 'float 4s ease-in-out infinite',
        'rotate': 'rotate 20s linear infinite',
        'pulse': 'pulse 2s ease-in-out infinite',
        'mac-gradient': 'macGradient 18s ease infinite',
      },
      keyframes: {
        glow: {
          '0%': { boxShadow: '0 8px 32px rgba(0, 0, 0, 0.1), inset 0 1px 0 rgba(255, 255, 255, 0.6), 0 0 20px rgba(255, 255, 255, 0.3)' },
          '100%': { boxShadow: '0 8px 32px rgba(0, 0, 0, 0.15), inset 0 1px 0 rgba(255, 255, 255, 0.8), 0 0 30px rgba(255, 255, 255, 0.5)' },
        },
        float: {
          '0%, 100%': { transform: 'translateY(0)' },
          '50%': { transform: 'translateY(-3px)' },
        },
        rotate: {
          'from': { transform: 'translate(-50%, -50%) rotate(0deg)' },
          'to': { transform: 'translate(-50%, -50%) rotate(360deg)' },
        },
        pulse: {
          '0%, 100%': { transform: 'scale(1)', opacity: '0.8' },
          '50%': { transform: 'scale(1.1)', opacity: '1' },
        },
        macGradient: {
          '0%': { backgroundPosition: '0% 50%' },
          '50%': { backgroundPosition: '100% 50%' },
          '100%': { backgroundPosition: '0% 50%' },
        },
      },
    },
  },
  plugins: [],
};

export default config;