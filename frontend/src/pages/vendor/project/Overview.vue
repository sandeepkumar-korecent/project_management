
<script setup lang="ts">
import { Badge } from 'frappe-ui'

defineProps<{
  project: any
}>()
</script>

<template>
  <div class="space-y-6">
    <div>
      <h1 class="text-2xl font-semibold text-ink-gray-9">
        Project Overview
      </h1>

      <p class="mt-1 text-sm text-ink-gray-5">
        Information about this assigned project.
      </p>
    </div>

    <section class="rounded-lg border border-outline-gray-1 bg-white p-6">
      <div class="flex flex-wrap items-start justify-between gap-4">
        <div>
          <h2 class="text-xl font-semibold text-ink-gray-9">
            {{ project.project_name }}
          </h2>

          <p class="mt-1 text-sm text-ink-gray-5">
            Project ID: {{ project.name }}
          </p>
        </div>

        <Badge
          :label="project.status || 'Not specified'"
          theme="blue"
          size="lg"
        />
      </div>

      <div class="mt-7 grid gap-6 border-t border-outline-gray-1 pt-6 sm:grid-cols-2 lg:grid-cols-3">
        <div>
          <p class="text-xs font-medium uppercase tracking-wide text-ink-gray-5">
            Client
          </p>
          <p class="mt-2 text-sm font-medium text-ink-gray-9">
            {{ project.client || '-' }}
          </p>
        </div>

        <div>
          <p class="text-xs font-medium uppercase tracking-wide text-ink-gray-5">
            Start Date
          </p>
          <p class="mt-2 text-sm font-medium text-ink-gray-9">
            {{ project.start_date || '-' }}
          </p>
        </div>

        <div>
          <p class="text-xs font-medium uppercase tracking-wide text-ink-gray-5">
            End Date
          </p>
          <p class="mt-2 text-sm font-medium text-ink-gray-9">
            {{ project.end_date || '-' }}
          </p>
        </div>
      </div>

      <div
        v-if="project.description"
        class="mt-7 border-t border-outline-gray-1 pt-6"
      >
        <h3 class="text-sm font-semibold text-ink-gray-9">
          Project Description
        </h3>

        <p class="mt-3 whitespace-pre-line text-sm leading-6 text-ink-gray-6">
          {{ project.description }}
        </p>
      </div>
    </section>
  </div>
</template>
