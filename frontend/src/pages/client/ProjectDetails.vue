
<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import { Alert, Button, Spinner, call } from 'frappe-ui'
import PortalLayout from '../PortalLayout.vue'

const route = useRoute()

const loading = ref(true)
const errorMessage = ref('')

const project = ref<any>(null)
const tasks = ref<any[]>([])
const deliverables = ref<any[]>([])
const members = ref<any[]>([])

const projectName = computed(() => String(route.params.projectName || ''))

async function loadProjectDetails() {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await call(
      'project_management.api.client.get_project_details',
      {
        project_name: projectName.value
      }
    )

    project.value = response.project
    tasks.value = response.tasks || []
    deliverables.value = response.deliverables || []
    members.value = response.members || []
  } catch (error) {
    project.value = null
    tasks.value = []
    deliverables.value = []
    members.value = []
    errorMessage.value = 'Unable to load project details or you do not have access to this project.'
  } finally {
    loading.value = false
  }
}

watch(projectName, () => {
  if (projectName.value) {
    loadProjectDetails()
  }
}, { immediate: true })
</script>

<template>
  <PortalLayout>
    <div class="w-full space-y-6">

      <div
        v-if="loading"
        class="rounded-lg border border-outline-gray-1 bg-surface-base py-16 text-center"
      >
        <Spinner size="lg" theme="gray" class="mx-auto" />
        <p class="mt-3 text-sm text-ink-gray-6">Loading project details...</p>
      </div>

      <div
        v-else-if="errorMessage"
        class="rounded-lg border border-outline-gray-1 bg-surface-base p-6"
      >
        <Alert :description="errorMessage" theme="red" />

        <Button
          label="Try Again"
          variant="solid"
          theme="blue"
          @click="loadProjectDetails"
          class="mt-4"
        />
      </div>

      <div
        v-else-if="project"
        class="w-full"
      >
        <RouterView
          v-slot="{ Component }"
        >
          <component
            :is="Component"
            :project="project"
            :project-name="projectName"
            :members="members"
            :tasks="tasks"
            :deliverables="deliverables"
            @updated="loadProjectDetails"
          />
        </RouterView>
      </div>

    </div>
  </PortalLayout>
</template>
