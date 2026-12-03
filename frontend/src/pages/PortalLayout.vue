
<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { call } from 'frappe-ui'

const route = useRoute()
const router = useRouter()

const projects = ref<any[]>([])
const loadingProjects = ref(false)

const selectedProject = computed(() => String(route.params.projectName || ''))

const portalType = computed(() => {
  return route.path.startsWith('/client') ? 'client' : 'vendor'
})

const portalTitle = computed(() => {
  return portalType.value === 'client' ? 'Client Portal' : 'Vendor Portal'
})

const dashboardPath = computed(() => {
  return portalType.value === 'client'
    ? '/client/dashboard'
    : '/vendor/dashboard'
})

const projectPath = computed(() => {
  return portalType.value === 'client'
    ? '/client/project/'
    : '/vendor/project/'
})

const isProjectPage = computed(() => route.path.includes('/project/'))

const projectSections = computed(() => {
  if (portalType.value === 'client') {
    return [
      { label: 'Overview', path: 'overview', name: 'ClientProjectOverview' },
      { label: 'Discussion', path: 'discussion', name: 'Discussion' },
      { label: 'Client Members', path: 'members', name: 'ClientProjectMembers' },
      { label: 'Tasks & Comments', path: 'tasks', name: 'ClientProjectTasks' },
      { label: 'Deliverables & Review', path: 'deliverables', name: 'ClientProjectDeliverables' }
    ]
  }

  return [
    { label: 'Overview', path: 'overview', name: 'VendorProjectOverview' },
    { label: 'Discussion', path: 'discussion', name: 'VendorProjectDiscussion' },
    { label: 'Project Tasks', path: 'tasks', name: 'VendorProjectTasks' },
    { label: 'Submit Deliverable', path: 'submit-deliverable', name: 'VendorSubmitDeliverable' },
    { label: 'Submitted Deliverables', path: 'deliverables', name: 'VendorSubmittedDeliverables' }
  ]
})

async function loadProjects() {
  loadingProjects.value = true

  try {
    const api = portalType.value === 'client'
      ? 'project_management.api.client.get_dashboard'
      : 'project_management.api.vendor.get_dashboard'

    const response = await call(api)
    projects.value = response.projects || []
  } catch (error) {
    projects.value = []
  } finally {
    loadingProjects.value = false
  }
}

function isProjectActive(projectName: string) {
  return selectedProject.value === projectName
}

function isSectionActive(sectionName: string) {
  return route.name === sectionName
}

async function openProject(projectName: string) {
  await router.push(
    projectPath.value + encodeURIComponent(projectName)
  )
}

async function openSection(sectionPath: string) {
  if (!selectedProject.value) {
    return
  }

  if (sectionPath === 'discussion') {
    const workspace = encodeURIComponent('Project ' + selectedProject.value)
    const channelType = portalType.value === 'client' ? 'discussion' : 'external'
    const channel = 'project-' + selectedProject.value.toLowerCase() + '-' + channelType

    window.location.href = `/raven/${workspace}/${channel}`
    return
  }

  await router.push(
    `${projectPath.value}${encodeURIComponent(selectedProject.value)}/${sectionPath}`
  )
}

async function logout() {
  try {
    await call('/api/method/logout')
    router.replace('/login')
  } catch (error) {
    console.error('Unable to logout:', error)
  }
}

watch(portalType, () => {
  loadProjects()
}, { immediate: true })
</script>

<template>
  <div class="flex min-h-screen w-full bg-[#F3F5F8]">
    <aside class="sticky top-0 flex h-screen w-64 shrink-0 flex-col bg-[#14243A] text-white">
      <div class="border-b border-[#314258] px-6 py-7">
        <h1 class="text-xl font-semibold tracking-wide">
          Project Portal
        </h1>

        <p class="mt-2 text-xs font-medium uppercase tracking-widest text-[#AAB8CA]">
          {{ portalTitle }}
        </p>
      </div>

      <nav class="flex-1 space-y-7 overflow-y-auto px-4 py-6">
        <section>
          <p class="mb-3 px-3 text-xs font-semibold uppercase tracking-wider text-[#8495AC]">
            Main Menu
          </p>

          <div class="space-y-1">
            <button
              @click="router.push(dashboardPath)"
              class="w-full rounded-md border-l-2 px-4 py-3 text-left text-sm font-medium transition-colors"
              :class="!isProjectPage && !route.hash
                ? 'border-[#DCE6F1] bg-[#243B57] text-white'
                : 'border-transparent text-[#C2CDDA] hover:bg-[#243B57]'"
            >
              Dashboard
            </button>

            
          </div>
        </section>

        <section>
          <p class="mb-3 px-3 text-xs font-semibold uppercase tracking-wider text-[#8495AC]">
            My Projects
          </p>

          <p
            v-if="loadingProjects"
            class="px-3 py-2 text-xs text-[#AAB8CA]"
          >
            Loading projects...
          </p>

          <p
            v-else-if="projects.length === 0"
            class="px-3 py-2 text-xs text-[#AAB8CA]"
          >
            No projects assigned.
          </p>

          <div v-else class="space-y-1">
            <button
              v-for="project in projects"
              :key="project.name"
              @click="openProject(project.name)"
              class="w-full rounded-md border-l-2 px-3 py-3 text-left text-sm transition-colors"
              :class="isProjectActive(project.name)
                ? 'border-[#DCE6F1] bg-[#243B57] font-medium text-white'
                : 'border-transparent text-[#C2CDDA] hover:bg-[#243B57]'"
            >
              <span class="block truncate">
                {{ project.project_name || project.name }}
              </span>

              <span
                v-if="isProjectActive(project.name)"
                class="mt-1 block text-xs text-[#AAB8CA]"
              >
                Selected project
              </span>
            </button>
          </div>
        </section>

        <section v-if="isProjectPage">
          <p class="mb-3 px-3 text-xs font-semibold uppercase tracking-wider text-[#8495AC]">
            Project Sections
          </p>

          <div class="space-y-1">
            <button
              v-for="section in projectSections"
              :key="section.path"
              @click="openSection(section.path)"
              class="w-full rounded-md border-l-2 px-3 py-2.5 text-left text-sm transition-colors"
              :class="isSectionActive(section.name)
                ? 'border-[#DCE6F1] bg-[#243B57] text-white'
                : 'border-transparent text-[#C2CDDA] hover:bg-[#243B57]'"
            >
              {{ section.label }}
            </button>
          </div>
        </section>
      </nav>

      <div class="border-t border-[#314258] p-4">
        <button
          @click="logout"
          class="w-full rounded-md px-4 py-3 text-left text-sm font-medium text-[#C2CDDA] transition-colors hover:bg-[#243B57] hover:text-white"
        >
          Logout
        </button>
      </div>
    </aside>

    <main class="min-w-0 flex-1 p-5 md:p-8">
      <slot />
    </main>
  </div>
</template>
