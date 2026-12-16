
<script setup lang="ts">
import { Badge } from 'frappe-ui'

defineProps<{
  project: any
}>()
</script>

<template>
  <div class="rounded-lg border border-outline-gray-1 bg-white p-6 shadow-sm">

    <div class="flex flex-wrap items-start justify-between gap-4">
      <div>
        <p class="text-xs font-semibold uppercase tracking-wider text-ink-gray-6">
          Project Overview
        </p>

        <h1 class="mt-2 text-2xl font-semibold text-ink-gray-9">
          {{ project.project_name }}
        </h1>

        <p class="mt-1 text-sm text-ink-gray-5">
          Project ID: {{ project.name }}
        </p>
      </div>

      <Badge :label="project.status" theme="blue" size="lg" />
    </div>

    <div class="mt-8 grid grid-cols-1 gap-6 border-t border-outline-gray-1 pt-6 sm:grid-cols-3">

      <div>
        <p class="text-sm text-ink-gray-5">
          Client
        </p>

        <p class="mt-1 font-medium text-ink-gray-9">
          {{ project.client || '-' }}
        </p>
      </div>

      <div>
        <p class="text-sm text-ink-gray-5">
          Start Date
        </p>

        <p class="mt-1 font-medium text-ink-gray-9">
          {{ project.start_date || '-' }}
        </p>
      </div>

      <div>
        <p class="text-sm text-ink-gray-5">
          End Date
        </p>

        <p class="mt-1 font-medium text-ink-gray-9">
          {{ project.end_date || '-' }}
        </p>
      </div>

    </div>

    <div
      v-if="project.description"
      class="mt-7 border-t border-outline-gray-1 pt-6"
    >
      <h2 class="mb-3 font-semibold text-ink-gray-9">
        Project Description
      </h2>

      <div
        class="project-description text-sm leading-7 text-ink-gray-6"
        v-html="project.description"
      ></div>
    </div>

    <div
      v-else
      class="mt-7 border-t border-outline-gray-1 pt-6"
    >
      <h2 class="font-semibold text-ink-gray-9">
        Project Description
      </h2>

      <p class="mt-2 text-sm text-ink-gray-5">
        No project description available.
      </p>
    </div>

  </div>
</template>

<style scoped>
.project-description :deep(p) {
  margin-bottom: 0.75rem;
}

.project-description :deep(ul),
.project-description :deep(ol) {
  margin: 0.75rem 0;
  padding-left: 1.5rem;
  list-style: revert;
}

.project-description :deep(a) {
  color: #243B57;
  text-decoration: underline;
}
</style>
