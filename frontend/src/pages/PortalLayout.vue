
<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import {
  Sidebar,
  SidebarCollapseToggle,
  SidebarItem,
  SidebarLabel,
  Spinner,
  call
} from 'frappe-ui'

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
  <div class="flex min-h-screen w-full bg-surface-gray-1">
    <Sidebar
      aria-label="Project portal navigation"
      width="16rem"
      collapsed-width="3rem"
      class="sticky top-0 !h-screen shrink-0 !bg-[#14243A]"
    >
      <div class="border-b border-[#314258] px-5 py-5">
        <div class="hidden sm:block">
          <h1 class="text-xl font-semibold tracking-wide text-white">
            Project Portal
          </h1>
          <p class="mt-2 text-xs font-medium uppercase tracking-widest text-[#AAB8CA]">
            {{ portalTitle }}
          </p>
        </div>
        <span class="block text-center text-lg font-semibold text-white sm:hidden">
          P
        </span>
      </div>

      <SidebarCollapseToggle
        class="mx-3 mt-3 !rounded-md hover:!bg-[#243B57]"
      />

      <div class="flex-1 space-y-5 overflow-y-auto px-3 py-4">
        <section>
          <SidebarLabel divider>
            <span class="text-xs font-semibold uppercase tracking-wider text-[#8495AC]">
              Main Menu
            </span>
          </SidebarLabel>

          <SidebarItem
            label="Dashboard"
            :active="!isProjectPage && !route.hash"
            class="my-1 !rounded-md"
            :class="!isProjectPage && !route.hash
              ? '!bg-[#243B57]'
              : 'hover:!bg-[#243B57]'"
            @click="router.push(dashboardPath)"
          >
            <template #prefix>
              <span class="lucide-layout-dashboard size-4 text-[#C2CDDA]" />
            </template>
            <span
              class="text-sm"
              :class="!isProjectPage && !route.hash ? 'font-medium text-white' : 'text-[#C2CDDA]'"
            >
              Dashboard
            </span>
          </SidebarItem>
        </section>

        <section>
          <SidebarLabel divider>
            <span class="text-xs font-semibold uppercase tracking-wider text-[#8495AC]">
              My Projects
            </span>
          </SidebarLabel>

          <div
            v-if="loadingProjects"
            class="flex items-center gap-2 px-2 py-2 text-xs text-[#AAB8CA]"
          >
            <Spinner size="sm" theme="gray" />
            <span class="max-sm:hidden">Loading projects...</span>
          </div>

          <p
            v-else-if="projects.length === 0"
            class="px-2 py-2 text-xs text-[#AAB8CA] max-sm:hidden"
          >
            No projects assigned.
          </p>

          <div v-else>
            <SidebarItem
              v-for="project in projects"
              :key="project.name"
              :label="project.project_name || project.name"
              :active="isProjectActive(project.name)"
              class="my-1 !rounded-md"
              :class="isProjectActive(project.name)
                ? '!bg-[#243B57]'
                : 'hover:!bg-[#243B57]'"
              @click="openProject(project.name)"
            >
              <template #prefix>
                <span class="lucide-folder-kanban size-4 text-[#C2CDDA]" />
              </template>
              <span
                class="block truncate text-sm"
                :class="isProjectActive(project.name) ? 'font-medium text-white' : 'text-[#C2CDDA]'"
              >
                {{ project.project_name || project.name }}
              </span>
            </SidebarItem>
          </div>
        </section>

        <section v-if="isProjectPage">
          <SidebarLabel divider>
            <span class="text-xs font-semibold uppercase tracking-wider text-[#8495AC]">
              Project Sections
            </span>
          </SidebarLabel>

          <SidebarItem
            v-for="section in projectSections"
            :key="section.path"
            :label="section.label"
            :active="isSectionActive(section.name)"
            class="my-1 !rounded-md"
            :class="isSectionActive(section.name)
              ? '!bg-[#243B57]'
              : 'hover:!bg-[#243B57]'"
            @click="openSection(section.path)"
          >
            <template #prefix>
              <span class="lucide-file-text size-4 text-[#C2CDDA]" />
            </template>
            <span
              class="text-sm"
              :class="isSectionActive(section.name) ? 'font-medium text-white' : 'text-[#C2CDDA]'"
            >
              {{ section.label }}
            </span>
          </SidebarItem>
        </section>
      </div>

      <div class="border-t border-[#314258] p-3">
        <SidebarItem
          label="Logout"
          class="!rounded-md hover:!bg-[#243B57]"
          @click="logout"
        >
          <template #prefix>
            <span class="lucide-log-out size-4 text-[#C2CDDA]" />
          </template>
          <span class="text-sm font-medium text-[#C2CDDA]">Logout</span>
        </SidebarItem>
      </div>
    </Sidebar>

    <main class="min-w-0 flex-1 p-5 md:p-8">
      <slot />
    </main>
  </div>
</template>
