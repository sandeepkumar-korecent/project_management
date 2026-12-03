
<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import { call } from 'frappe-ui'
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
        class="rounded-lg border border-slate-200 bg-white py-16 text-center text-sm text-slate-500"
      >
        Loading project details...
      </div>

      <div
        v-else-if="errorMessage"
        class="rounded-lg border border-slate-200 bg-white p-6"
      >
        <p class="text-sm text-slate-600">
          {{ errorMessage }}
        </p>

        <button
          @click="loadProjectDetails"
          class="mt-4 rounded-md bg-[#14243A] px-4 py-2 text-sm font-medium text-white hover:bg-[#243B57]"
        >
          Try Again
        </button>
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
