
<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { Button, Spinner, call } from 'frappe-ui'

const router = useRouter()

const message = ref('Checking your login...')

onMounted(async () => {
  try {
    const response = await call(
      'project_management.api.portal.get_portal_session'
    )

    if (!response.logged_in) {
      router.replace('/login')
      return
    }

    if (response.role === 'client') {
      router.replace('/client/dashboard')
      return
    }

    if (response.role === 'vendor') {
      router.replace('/vendor/dashboard')
      return
    }

    message.value = 'You do not have permission to access this portal.'

  } catch (error) {
    message.value = 'Unable to check your login. Please try again.'
  }
})
</script>

<template>
  <div class="flex min-h-screen items-center justify-center bg-surface-gray-1">
    <div class="rounded-xl bg-white p-8 text-center shadow-sm">
      <Spinner
        v-if="message === 'Checking your login...'"
        size="lg"
        theme="gray"
        class="mx-auto mb-4"
      />
      <p class="text-lg text-ink-gray-7">
        {{ message }}
      </p>

      <Button
        label="Go to Login"
        route="/login"
        variant="ghost"
        theme="blue"
        class="mt-4"
      />
    </div>
  </div>
</template>
