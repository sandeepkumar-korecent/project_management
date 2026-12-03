
<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { call } from 'frappe-ui'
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

function getStatusClass(status: string) {
  const value = (status || '').toLowerCase()

  if (value === 'completed' || value === 'accepted') {
    return 'bg-emerald-50 text-emerald-700 ring-emerald-200'
  }

  if (value === 'in progress' || value === 'submitted') {
    return 'bg-blue-50 text-blue-700 ring-blue-200'
  }

  if (value === 'blocked' || value === 'changes requested') {
    return 'bg-amber-50 text-amber-700 ring-amber-200'
  }

  if (value === 'open') {
    return 'bg-slate-100 text-slate-700 ring-slate-200'
  }

  return 'bg-slate-100 text-slate-600 ring-slate-200'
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
          <p class="text-xs font-semibold uppercase tracking-widest text-[#647B96]">
            Workspace
          </p>

          <h1 class="mt-1 text-2xl font-bold tracking-tight text-[#14243A] sm:text-3xl">
            Client Dashboard
          </h1>

          <p class="mt-2 text-sm text-slate-500">
            Track your projects, tasks and overall progress.
          </p>
        </div>

        <button
          @click="loadDashboard"
          :disabled="loading"
          class="inline-flex items-center justify-center gap-2 self-start rounded-lg border border-slate-200 bg-white px-4 py-2.5 text-sm font-medium text-[#243B57] shadow-sm transition hover:border-[#9AADC2] hover:bg-slate-50 disabled:cursor-not-allowed disabled:opacity-50 sm:self-auto"
        >
          <svg
            class="h-4 w-4"
            :class="{ 'animate-spin': loading }"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            stroke-width="1.8"
          >
            <path
              stroke-linecap="round"
              stroke-linejoin="round"
              d="M20 11a8.1 8.1 0 0 0-14.9-3M4 4v4h4M4 13a8.1 8.1 0 0 0 14.9 3M20 20v-4h-4"
            />
          </svg>
          Refresh
        </button>
      </div>

      <div
        v-if="loading"
        class="rounded-xl border border-slate-200 bg-white px-6 py-20 text-center shadow-sm"
      >
        <div class="mx-auto h-8 w-8 animate-spin rounded-full border-2 border-slate-200 border-t-[#243B57]"></div>

        <p class="mt-4 text-sm font-medium text-[#243B57]">
          Loading your dashboard...
        </p>

        <p class="mt-1 text-xs text-slate-400">
          Please wait while we fetch your project information.
        </p>
      </div>

      <div
        v-else-if="errorMessage"
        class="rounded-xl border border-red-200 bg-white p-8 shadow-sm"
      >
        <h2 class="text-base font-semibold text-[#14243A]">
          Unable to load dashboard
        </h2>

        <p class="mt-2 text-sm text-red-600">
          {{ errorMessage }}
        </p>

        <button
          @click="loadDashboard"
          class="mt-5 rounded-lg bg-[#14243A] px-5 py-2.5 text-sm font-medium text-white transition hover:bg-[#243B57]"
        >
          Try Again
        </button>
      </div>

      <template v-else>

        <section>
          <div class="mb-5">
            <h2 class="text-base font-bold text-[#14243A]">
              Project Overview
            </h2>

            <p class="mt-1 text-sm text-slate-500">
              A quick summary of your project activities.
            </p>
          </div>

          <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">

            <div class="relative overflow-hidden rounded-xl border border-slate-200 bg-white p-5 shadow-sm transition hover:-translate-y-0.5 hover:shadow-md">
              <div class="absolute left-0 top-0 h-full w-1 bg-[#243B57]"></div>

              <p class="text-sm font-medium text-slate-500">
                Total Projects
              </p>

              <div class="mt-4 flex items-end justify-between">
                <h2 class="text-3xl font-bold tracking-tight text-[#14243A]">
                  {{ dashboard.total_projects }}
                </h2>

                <div class="rounded-lg bg-[#EAF0F6] p-2.5 text-[#243B57]">
                  <svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7">
                    <rect x="3" y="4" width="18" height="16" rx="2"/>
                    <path d="M8 4V2m8 2V2M3 9h18"/>
                  </svg>
                </div>
              </div>

              <p class="mt-3 text-xs text-slate-400">
                Projects assigned to you
              </p>
            </div>

            <div class="relative overflow-hidden rounded-xl border border-slate-200 bg-white p-5 shadow-sm transition hover:-translate-y-0.5 hover:shadow-md">
              <div class="absolute left-0 top-0 h-full w-1 bg-blue-500"></div>

              <p class="text-sm font-medium text-slate-500">
                Total Tasks
              </p>

              <div class="mt-4 flex items-end justify-between">
                <h2 class="text-3xl font-bold tracking-tight text-[#14243A]">
                  {{ dashboard.total_tasks }}
                </h2>

                <div class="rounded-lg bg-blue-50 p-2.5 text-blue-700">
                  <svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7">
                    <path stroke-linecap="round" stroke-linejoin="round" d="m8 12 2.5 2.5L16 9M4 5h16v15H4z"/>
                    <path stroke-linecap="round" d="M8 5V3h8v2"/>
                  </svg>
                </div>
              </div>

              <p class="mt-3 text-xs text-slate-400">
                Tasks across your projects
              </p>
            </div>

            <div class="relative overflow-hidden rounded-xl border border-slate-200 bg-white p-5 shadow-sm transition hover:-translate-y-0.5 hover:shadow-md">
              <div class="absolute left-0 top-0 h-full w-1 bg-emerald-500"></div>

              <p class="text-sm font-medium text-slate-500">
                Completed Tasks
              </p>

              <div class="mt-4 flex items-end justify-between">
                <h2 class="text-3xl font-bold tracking-tight text-[#14243A]">
                  {{ dashboard.completed_tasks }}
                </h2>

                <div class="rounded-lg bg-emerald-50 p-2.5 text-emerald-700">
                  <svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7">
                    <circle cx="12" cy="12" r="9"/>
                    <path stroke-linecap="round" stroke-linejoin="round" d="m8 12 2.5 2.5L16 9"/>
                  </svg>
                </div>
              </div>

              <p class="mt-3 text-xs text-slate-400">
                Successfully completed
              </p>
            </div>

            <div class="relative overflow-hidden rounded-xl border border-slate-200 bg-white p-5 shadow-sm transition hover:-translate-y-0.5 hover:shadow-md">
              <div class="absolute left-0 top-0 h-full w-1 bg-amber-500"></div>

              <p class="text-sm font-medium text-slate-500">
                Pending Tasks
              </p>

              <div class="mt-4 flex items-end justify-between">
                <h2 class="text-3xl font-bold tracking-tight text-[#14243A]">
                  {{ dashboard.pending_tasks }}
                </h2>

                <div class="rounded-lg bg-amber-50 p-2.5 text-amber-700">
                  <svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7">
                    <circle cx="12" cy="12" r="9"/>
                    <path stroke-linecap="round" stroke-linejoin="round" d="M12 7v5l3 2"/>
                  </svg>
                </div>
              </div>

              <p class="mt-3 text-xs text-slate-400">
                Tasks yet to be completed
              </p>
            </div>

          </div>
        </section>

        <section
          id="projects"
          class="scroll-mt-6 overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm"
        >
          <div class="flex flex-col justify-between gap-3 border-b border-slate-100 px-5 py-5 sm:flex-row sm:items-center sm:px-6">
            <div>
              <h2 class="text-base font-bold text-[#14243A]">
                My Projects
              </h2>

              <p class="mt-1 text-sm text-slate-500">
                View your assigned projects and their current progress.
              </p>
            </div>

            <span class="w-fit rounded-full bg-[#EAF0F6] px-3 py-1 text-xs font-semibold text-[#243B57]">
              {{ dashboard.projects.length }} Projects
            </span>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full min-w-[700px] text-left text-sm">
              <thead class="bg-slate-50/80 text-xs uppercase tracking-wide text-slate-500">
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

              <tbody class="divide-y divide-slate-100">
                <tr
                  v-for="project in dashboard.projects"
                  :key="project.name"
                  class="transition hover:bg-slate-50/80"
                >
                  <td class="px-6 py-4">
                    <p class="font-semibold text-[#14243A]">
                      {{ project.project_name }}
                    </p>

                    <p class="mt-1 text-xs text-slate-400">
                      {{ project.name }}
                    </p>
                  </td>

                  <td class="px-5 py-4">
                    <span
                      class="inline-flex rounded-full px-2.5 py-1 text-xs font-medium ring-1 ring-inset"
                      :class="getStatusClass(project.status)"
                    >
                      {{ project.status || 'Not Set' }}
                    </span>
                  </td>

                  <td class="whitespace-nowrap px-5 py-4 text-slate-600">
                    {{ project.start_date || '-' }}
                  </td>

                  <td class="whitespace-nowrap px-5 py-4 text-slate-600">
                    {{ project.end_date || '-' }}
                  </td>

                  <td class="px-5 py-4">
                    <button
                      @click="openProject(project.name)"
                      class="inline-flex items-center gap-1 font-semibold text-[#243B57] transition hover:text-blue-700"
                    >
                      View Details

                      <svg class="h-4 w-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                        <path stroke-linecap="round" stroke-linejoin="round" d="M5 12h14m-6-6 6 6-6 6"/>
                      </svg>
                    </button>
                  </td>
                </tr>

                <tr v-if="dashboard.projects.length === 0">
                  <td colspan="5" class="px-6 py-12 text-center">
                    <p class="text-sm font-medium text-slate-600">
                      No projects available
                    </p>

                    <p class="mt-1 text-xs text-slate-400">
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
