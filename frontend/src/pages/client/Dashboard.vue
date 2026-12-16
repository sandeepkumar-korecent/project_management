
<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { Alert, Badge, Button, Spinner, call } from 'frappe-ui'
import PortalLayout from '../PortalLayout.vue'

const router = useRouter()

const loading = ref(true)
const errorMessage = ref('')

const dashboard = ref({
  total_projects: 0,
  total_tasks: 0,
  completed_tasks: 0,
  pending_tasks: 0,
  projects: [] as any[],
  tasks: [] as any[],
  deliverables: [] as any[]
})

async function loadDashboard() {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await call(
      'project_management.api.client.get_dashboard'
    )

    dashboard.value = {
      total_projects: response.total_projects || 0,
      total_tasks: response.total_tasks || 0,
      completed_tasks: response.completed_tasks || 0,
      pending_tasks: response.pending_tasks || 0,
      projects: response.projects || [],
      tasks: response.tasks || [],
      deliverables: response.deliverables || []
    }
  } catch (error) {
    errorMessage.value = 'Unable to load dashboard. Please try again.'
  } finally {
    loading.value = false
  }
}

function openProject(projectName: string) {
  router.push(`/client/project/${encodeURIComponent(projectName)}`)
}

function getStatusTheme(status: string) {
  const value = (status || '').toLowerCase()

  if (value === 'completed' || value === 'accepted') {
    return 'green'
  }

  if (value === 'in progress' || value === 'submitted') {
    return 'blue'
  }

  if (value === 'blocked' || value === 'changes requested') {
    return 'amber'
  }

  return 'gray'
}

onMounted(() => {
  loadDashboard()
})
</script>

<template>
  <PortalLayout>
    <div class="mx-auto w-full max-w-7xl space-y-7">

      <div class="flex flex-col justify-between gap-4 sm:flex-row sm:items-center">
        <div>
          <p class="text-xs font-semibold uppercase tracking-widest text-ink-gray-5">
            Workspace
          </p>

          <h1 class="mt-1 text-2xl font-bold tracking-tight text-ink-gray-9 sm:text-3xl">
            Client Dashboard
          </h1>

          <p class="mt-2 text-sm text-ink-gray-5">
            Track your projects, tasks and overall progress.
          </p>
        </div>

        <Button
          label="Refresh"
          iconLeft="lucide-refresh-cw"
          variant="outline"
          theme="gray"
          size="md"
          @click="loadDashboard"
          :loading="loading"
          class="self-start sm:self-auto"
        />
      </div>

      <div
        v-if="loading"
        class="rounded-6 border border-outline-gray-1 bg-surface-base px-6 py-20 text-center"
      >
        <Spinner size="lg" theme="gray" class="mx-auto" />

        <p class="mt-4 text-sm font-medium text-ink-gray-8">
          Loading your dashboard...
        </p>

        <p class="mt-1 text-xs text-ink-gray-5">
          Please wait while we fetch your project information.
        </p>
      </div>

      <div
        v-else-if="errorMessage"
        class="rounded-6 border border-outline-gray-1 bg-surface-base p-6"
      >
        <Alert
          title="Unable to load dashboard"
          :description="errorMessage"
          theme="red"
        />
        <Button
          label="Try Again"
          variant="solid"
          theme="blue"
          class="mt-5"
          @click="loadDashboard"
        />
      </div>

      <template v-else>

        <section>
          <div class="mb-5">
            <h2 class="text-base font-bold text-ink-gray-9">
              Project Overview
            </h2>

            <p class="mt-1 text-sm text-ink-gray-5">
              A quick summary of your project activities.
            </p>
          </div>

          <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
            <article class="rounded-6 border border-outline-gray-1 bg-surface-base p-5">
              <p class="text-sm font-medium text-ink-gray-5">
                Total Projects
              </p>
              <p class="mt-3 text-3xl font-semibold tabular-nums tracking-tight text-ink-gray-9">
                {{ dashboard.total_projects }}
              </p>
              <p class="mt-2 text-xs text-ink-gray-5">
                Projects assigned to you
              </p>
            </article>

            <article class="rounded-6 border border-outline-gray-1 bg-surface-base p-5">
              <p class="text-sm font-medium text-ink-gray-5">
                Total Tasks
              </p>
              <p class="mt-3 text-3xl font-semibold tabular-nums tracking-tight text-ink-gray-9">
                {{ dashboard.total_tasks }}
              </p>
              <p class="mt-2 text-xs text-ink-gray-5">
                Tasks across your projects
              </p>
            </article>

            <article class="rounded-6 border border-outline-gray-1 bg-surface-base p-5">
              <p class="text-sm font-medium text-ink-gray-5">
                Completed Tasks
              </p>
              <p class="mt-3 text-3xl font-semibold tabular-nums tracking-tight text-ink-gray-9">
                {{ dashboard.completed_tasks }}
              </p>
              <p class="mt-2 text-xs text-ink-gray-5">
                Successfully completed
              </p>
            </article>

            <article class="rounded-6 border border-outline-gray-1 bg-surface-base p-5">
              <p class="text-sm font-medium text-ink-gray-5">
                Pending Tasks
              </p>
              <p class="mt-3 text-3xl font-semibold tabular-nums tracking-tight text-ink-gray-9">
                {{ dashboard.pending_tasks }}
              </p>
              <p class="mt-2 text-xs text-ink-gray-5">
                Tasks yet to be completed
              </p>
            </article>
          </div>
        </section>

        <section
          id="projects"
          class="scroll-mt-6 overflow-hidden rounded-xl border border-outline-gray-1 bg-white shadow-sm"
        >
          <div class="flex flex-col justify-between gap-3 border-b border-outline-gray-1 px-5 py-5 sm:flex-row sm:items-center sm:px-6">
            <div>
              <h2 class="text-base font-bold text-ink-gray-9">
                My Projects
              </h2>

              <p class="mt-1 text-sm text-ink-gray-5">
                View your assigned projects and their current progress.
              </p>
            </div>

            <Badge :label="`${dashboard.projects.length} Projects`" theme="gray" />
          </div>

          <div class="overflow-x-auto">
            <table class="w-full min-w-[700px] text-left text-sm">
              <thead class="bg-surface-gray-1/80 text-xs uppercase tracking-wide text-ink-gray-5">
                <tr>
                  <th class="px-6 py-4 font-semibold">
                    Project
                  </th>

                  <th class="px-5 py-4 font-semibold">
                    Status
                  </th>

                  <th class="px-5 py-4 font-semibold">
                    Start Date
                  </th>

                  <th class="px-5 py-4 font-semibold">
                    End Date
                  </th>

                  <th class="px-5 py-4 font-semibold">
                    Action
                  </th>
                </tr>
              </thead>

              <tbody class="divide-y divide-outline-gray-1">
                <tr
                  v-for="project in dashboard.projects"
                  :key="project.name"
                  class="transition hover:bg-surface-gray-1/80"
                >
                  <td class="px-6 py-4">
                    <p class="font-semibold text-ink-gray-9">
                      {{ project.project_name }}
                    </p>

                    <p class="mt-1 text-xs text-ink-gray-4">
                      {{ project.name }}
                    </p>
                  </td>

                  <td class="px-5 py-4">
                    <Badge
                      :label="project.status || 'Not Set'"
                      :theme="getStatusTheme(project.status)"
                    />
                  </td>

                  <td class="whitespace-nowrap px-5 py-4 text-ink-gray-6">
                    {{ project.start_date || '-' }}
                  </td>

                  <td class="whitespace-nowrap px-5 py-4 text-ink-gray-6">
                    {{ project.end_date || '-' }}
                  </td>

                  <td class="px-5 py-4">
                    <Button
                      label="View Details"
                      iconRight="lucide-arrow-right"
                      variant="ghost"
                      theme="gray"
                      size="xs"
                      @click="openProject(project.name)"
                    />
                  </td>
                </tr>

                <tr v-if="dashboard.projects.length === 0">
                  <td colspan="5" class="px-6 py-12 text-center">
                    <p class="text-sm font-medium text-ink-gray-6">
                      No projects available
                    </p>
                    <p class="mt-1 text-xs text-ink-gray-4">
                      Your assigned projects will appear here.
                    </p>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </section>

      </template>
    </div>
  </PortalLayout>
</template>
