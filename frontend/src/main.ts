import { createApp, watch } from 'vue'
import { useColorScheme } from 'frappe-ui'
import App from './App.vue'
import { router } from './router'
import './style.css'

// Start theme handling for every page, including those outside the portal layout,
// and keep the phone's status bar the same color as the page.
const { resolvedColorScheme } = useColorScheme()
watch(
  resolvedColorScheme,
  () => {
    // Draw the color and read it back: the token is oklch, which not every
    // browser accepts in theme-color.
    const context = document.createElement('canvas').getContext('2d')
    if (!context) return
    context.fillStyle = getComputedStyle(document.body).backgroundColor
    context.fillRect(0, 0, 1, 1)
    const [r, g, b] = context.getImageData(0, 0, 1, 1).data
    document
      .querySelector('meta[name="theme-color"]')
      ?.setAttribute('content', `rgb(${r}, ${g}, ${b})`)
  },
  { immediate: true, flush: 'post' },
)

createApp(App).use(router).mount('#app')
