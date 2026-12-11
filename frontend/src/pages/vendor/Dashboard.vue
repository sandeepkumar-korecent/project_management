
<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { Alert, Badge, Button, Progress, Spinner, call } from 'frappe-ui'
import PortalLayout from '../PortalLayout.vue'

const router = useRouter()

const loading = ref(true)
const errorMessage = ref('')

const summary = ref({
  total_projects: 0,
  total_tasks: 0,
  completed_tasks: 0,
  total_deliverables: 0
})

const projects = ref<any[]>([])
const tasks = ref<any[]>([])
const deliverables = ref<any[]>([])

async function loadDashboard() {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await call(
      'project_management.api.vendor.get_dashboard'
    )

    summary.value = response.summary || {
      total_projects: 0,
      total_tasks: 0,
      completed_tasks: 0,
      total_deliverables: 0
    }

    projects.value = response.projects || []
    tasks.value = response.tasks || []
    deliverables.value = response.deliverables || []
  } catch (error) {
    errorMessage.value = 'Unable to load vendor dashboard. Please try again.'
  } finally {
    loading.value = false
  }
}

function openProject(projectName: string) {
  router.push(`/vendor/project/${encodeURIComponent(projectName)}`)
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

function getProgress(progress: number) {
  return Math.min(100, Math.max(0, Number(progress) || 0))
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
            Vendor Dashboard
          </h1>

          <p class="mt-2 text-sm text-ink-gray-5">
            Track your assigned projects, tasks and deliverables.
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

        <section class="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">

          <article class="rounded-6 border border-outline-gray-1 bg-surface-base p-5">
            <p class="text-sm font-medium text-ink-gray-5">
              Assigned Projects
            </p>
            <p class="mt-3 text-3xl font-semibold tabular-nums tracking-tight text-ink-gray-9">
              {{ summary.total_projects }}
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
              {{ summary.total_tasks }}
            </p>
            <p class="mt-2 text-xs text-ink-gray-5">
              Tasks assigned to you
            </p>
          </article>

          <article class="rounded-6 border border-outline-gray-1 bg-surface-base p-5">
            <p class="text-sm font-medium text-ink-gray-5">
              Completed Tasks
            </p>
            <p class="mt-3 text-3xl font-semibold tabular-nums tracking-tight text-ink-gray-9">
              {{ summary.completed_tasks }}
            </p>
            <p class="mt-2 text-xs text-ink-gray-5">
              Tasks successfully completed
            </p>
          </article>

          <article class="rounded-6 border border-outline-gray-1 bg-surface-base p-5">
            <p class="text-sm font-medium text-ink-gray-5">
              Total Deliverables
            </p>
            <p class="mt-3 text-3xl font-semibold tabular-nums tracking-tight text-ink-gray-9">
              {{ summary.total_deliverables }}
            </p>
            <p class="mt-2 text-xs text-ink-gray-5">
              Deliverables submitted
            </p>
          </article>
        </section>

        <section
          id="projects"
          class="scroll-mt-6 overflow-hidden rounded-xl border border-outline-gray-1 bg-white shadow-sm"
        >
          <div class="flex flex-col justify-between gap-3 border-b border-outline-gray-1 px-5 py-5 sm:flex-row sm:items-center sm:px-6">
            <div>
              <h2 class="text-base font-bold text-ink-gray-9">
                My Assigned Projects
              </h2>

              <p class="mt-1 text-sm text-ink-gray-5">
                Projects assigned to your vendor account.
              </p>
            </div>

            <Badge :label="`${projects.length} Projects`" theme="gray" />
          </div>

          <div class="overflow-x-auto">
            <table class="w-full min-w-[800px] text-left text-sm">
              <thead class="bg-surface-gray-1/80 text-xs uppercase tracking-wide text-ink-gray-5">
                <tr>
                  <th class="px-6 py-4 font-semibold">Project</th>
                  <th class="px-5 py-4 font-semibold">Client</th>
                  <th class="px-5 py-4 font-semibold">Status</th>
                  <th class="px-5 py-4 font-semibold">Start Date</th>
                  <th class="px-5 py-4 font-semibold">End Date</th>
                  <th class="px-5 py-4 font-semibold">Action</th>
                </tr>
              </thead>

              <tbody class="divide-y divide-outline-gray-1">
                <tr
                  v-for="project in projects"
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

                  <td class="px-5 py-4 text-ink-gray-6">
                    {{ project.client || '-' }}
                  </td>

                  <td class="px-5 py-4">
                    <Badge
                      :label="project.status || 'Not Set'"
                      :theme="getStatusTheme(project.status)"
                    />
                  </td>

                  <td class="px-5 py-4 text-ink-gray-6">
                    {{ project.start_date || '-' }}
                  </td>

                  <td class="px-5 py-4 text-ink-gray-6">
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

                <tr v-if="projects.length === 0">
                  <td colspan="6" class="px-6 py-12 text-center">
                    <p class="text-sm font-medium text-ink-gray-6">
                      No projects assigned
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

        <section class="overflow-hidden rounded-xl border border-outline-gray-1 bg-white shadow-sm">
          <div class="flex items-center justify-between border-b border-outline-gray-1 px-5 py-5 sm:px-6">
            <div>
              <h2 class="text-base font-bold text-ink-gray-9">
                Recent Project Tasks
              </h2>
              <p class="mt-1 text-sm text-ink-gray-5">
                Keep track of your assigned work and progress.
              </p>
            </div>

            <Badge :label="`${tasks.length} Tasks`" theme="blue" />
          </div>

          <div class="overflow-x-auto">
            <table class="w-full min-w-[700px] text-left text-sm">
              <thead class="bg-surface-gray-1/80 text-xs uppercase tracking-wide text-ink-gray-5">
                <tr>
                  <th class="px-6 py-4 font-semibold">Task</th>
                  <th class="px-5 py-4 font-semibold">Project</th>
                  <th class="px-5 py-4 font-semibold">Status</th>
                  <th class="px-5 py-4 font-semibold">Due Date</th>
                  <th class="px-5 py-4 font-semibold">Progress</th>
                </tr>
              </thead>

              <tbody class="divide-y divide-outline-gray-1">
                <tr
                  v-for="task in tasks"
                  :key="task.name"
                  class="transition hover:bg-surface-gray-1/80"
                >
                  <td class="px-6 py-4 font-semibold text-ink-gray-9">
                    {{ task.task_title }}
                  </td>

                  <td class="px-5 py-4 text-ink-gray-6">
                    {{ task.project }}
                  </td>

                  <td class="px-5 py-4">
                    <Badge
                      :label="task.status || 'Not Set'"
                      :theme="getStatusTheme(task.status)"
                    />
                  </td>

                  <td class="px-5 py-4 text-ink-gray-6">
                    {{ task.due_date || '-' }}
                  </td>

                  <td class="px-5 py-4">
                    <div class="flex w-28 items-center gap-3">
                      <Progress :value="getProgress(task.progress)" class="flex-1" />
                      <span class="text-xs font-semibold tabular-nums text-ink-gray-6">
                        {{ getProgress(task.progress) }}%
                      </span>
                    </div>
                  </td>
                </tr>

                <tr v-if="tasks.length === 0">
                  <td colspan="5" class="px-6 py-12 text-center">
                    <p class="text-sm font-medium text-ink-gray-6">
                      No tasks found
                    </p>
                    <p class="mt-1 text-xs text-ink-gray-4">
                      Your assigned tasks will appear here.
                    </p>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </section>

        <section class="overflow-hidden rounded-xl border border-outline-gray-1 bg-white shadow-sm">
          <div class="flex items-center justify-between border-b border-outline-gray-1 px-5 py-5 sm:px-6">
            <div>
              <h2 class="text-base font-bold text-ink-gray-9">
                Recent Deliverables
              </h2>
              <p class="mt-1 text-sm text-ink-gray-5">
                Review the files you have submitted to clients.
              </p>
            </div>

            <Badge :label="`${deliverables.length} Deliverables`" theme="amber" />
          </div>

          <div class="overflow-x-auto">
            <table class="w-full min-w-[700px] text-left text-sm">
              <thead class="bg-surface-gray-1/80 text-xs uppercase tracking-wide text-ink-gray-5">
                <tr>
                  <th class="px-6 py-4 font-semibold">Deliverable</th>
                  <th class="px-5 py-4 font-semibold">Project</th>
                  <th class="px-5 py-4 font-semibold">Status</th>
                  <th class="px-5 py-4 font-semibold">Submitted On</th>
                  <th class="px-5 py-4 font-semibold">File</th>
                </tr>
              </thead>

              <tbody class="divide-y divide-outline-gray-1">
                <tr
                  v-for="item in deliverables"
                  :key="item.name"
                  class="transition hover:bg-surface-gray-1/80"
                >
                  <td class="px-6 py-4 font-semibold text-ink-gray-9">
                    {{ item.deliverable_name }}
                  </td>

                  <td class="px-5 py-4 text-ink-gray-6">
                    {{ item.project }}
                  </td>

                  <td class="px-5 py-4">
                    <Badge
                      :label="item.status || 'Not Set'"
                      :theme="getStatusTheme(item.status)"
                    />
                  </td>

                  <td class="px-5 py-4 text-ink-gray-6">
                    {{ item.submitted_on || '-' }}
                  </td>

                  <td class="px-5 py-4">
                    <a
                      v-if="item.file"
                      :href="item.file"
                      target="_blank"
                      rel="noopener noreferrer"
                      class="inline-flex items-center gap-2 font-semibold text-ink-blue-link transition hover:text-ink-blue-link"
                    >
                      <svg class="h-4 w-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                        <path stroke-linecap="round" stroke-linejoin="round" d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/>
                        <path stroke-linecap="round" stroke-linejoin="round" d="M14 3v6h6M9 14h6M9 17h6"/>
                      </svg>
                      View File
                    </a>

                    <span v-else class="text-xs text-ink-gray-4">
                      No File
                    </span>
                  </td>
                </tr>

                <tr v-if="deliverables.length === 0">
                  <td colspan="5" class="px-6 py-12 text-center">
                    <p class="text-sm font-medium text-ink-gray-6">
                      No deliverables submitted yet
                    </p>
                    <p class="mt-1 text-xs text-ink-gray-4">
                      Your submitted deliverables will appear here.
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
