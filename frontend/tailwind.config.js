/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      fontFamily: {
        inter: ['Inter', 'sans-serif'],
      },
      colors: {
        aldebaran: {
          blue: '#0ea5e9', // Electric blue
          dark: '#0f172a', // Slate 900
          light: '#f8fafc',
          gold: '#eab308'  // Accent gold
        }
      }
    },
  },
  plugins: [],
}
