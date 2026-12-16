
<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { Alert, Button, FormControl, call } from 'frappe-ui'

const router = useRouter()

const username = ref('')
const password = ref('')

const loading = ref(false)
const errorMessage = ref('')

async function login() {
  if (!username.value || !password.value) {
    errorMessage.value = 'Please enter username and password.'
    return
  }

  loading.value = true
  errorMessage.value = ''

  try {
    await call('/api/method/login', {
      usr: username.value,
      pwd: password.value
    })

    router.replace('/')
  } catch (error) {
    errorMessage.value = 'Invalid username or password.'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="flex min-h-screen items-center justify-center bg-surface-gray-2 px-4">

    <div class="w-full max-w-md rounded-2xl bg-white p-8 shadow-lg">

      <div class="mb-8 text-center">
        <h1 class="text-3xl font-bold text-ink-gray-8">
          Project Portal
        </h1>

        <p class="mt-2 text-sm text-ink-gray-5">
          Login to access your project information
        </p>
      </div>

      <form @submit.prevent="login" class="space-y-5">

        <FormControl
            v-model="username"
            label="Username or Email"
            type="text"
            placeholder="Enter username or email"
            variant="outline"
            size="lg"
        />

        <FormControl
            v-model="password"
            label="Password"
            type="password"
            placeholder="Enter password"
            variant="outline"
            size="lg"
        />

        <Alert
          v-if="errorMessage"
          :description="errorMessage"
          theme="red"
        />

        <Button
          label="Login"
          variant="solid"
          theme="blue"
          :loading="loading"
          loading-text="Logging in..."
          type="submit"
          class="w-full"
        />

      </form>

    </div>
  </div>
</template>
