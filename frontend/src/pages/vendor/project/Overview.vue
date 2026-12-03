
<script setup lang="ts">
defineProps<{
  project: any
}>()
</script>

<template>
  <div class="space-y-6">
    <div>
      <h1 class="text-2xl font-semibold text-[#14243A]">
        Project Overview
      </h1>

      <p class="mt-1 text-sm text-slate-500">
        Information about this assigned project.
      </p>
    </div>

    <section class="rounded-lg border border-slate-200 bg-white p-6">
      <div class="flex flex-wrap items-start justify-between gap-4">
        <div>
          <h2 class="text-xl font-semibold text-[#14243A]">
            {{ project.project_name }}
          </h2>

          <p class="mt-1 text-sm text-slate-500">
            Project ID: {{ project.name }}
          </p>
        </div>

        <span class="rounded-md bg-[#DCE6F1] px-3 py-1.5 text-sm font-medium text-[#14243A]">
          {{ project.status || 'Not specified' }}
        </span>
      </div>

      <div class="mt-7 grid gap-6 border-t border-slate-100 pt-6 sm:grid-cols-2 lg:grid-cols-3">
        <div>
          <p class="text-xs font-medium uppercase tracking-wide text-slate-500">
            Client
          </p>
          <p class="mt-2 text-sm font-medium text-[#14243A]">
            {{ project.client || '-' }}
          </p>
        </div>

        <div>
          <p class="text-xs font-medium uppercase tracking-wide text-slate-500">
            Start Date
          </p>
          <p class="mt-2 text-sm font-medium text-[#14243A]">
            {{ project.start_date || '-' }}
          </p>
        </div>

        <div>
          <p class="text-xs font-medium uppercase tracking-wide text-slate-500">
            End Date
          </p>
          <p class="mt-2 text-sm font-medium text-[#14243A]">
            {{ project.end_date || '-' }}
          </p>
        </div>
      </div>

      <div
        v-if="project.description"
        class="mt-7 border-t border-slate-100 pt-6"
      >
        <h3 class="text-sm font-semibold text-[#14243A]">
          Project Description
        </h3>

        <p class="mt-3 whitespace-pre-line text-sm leading-6 text-slate-600">
          {{ project.description }}
        </p>
      </div>
    </section>
  </div>
</template>
