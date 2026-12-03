
<script setup lang="ts">
defineProps<{
  project: any
}>()
</script>

<template>
  <div class="rounded-lg border border-slate-200 bg-white p-6 shadow-sm">

    <div class="flex flex-wrap items-start justify-between gap-4">
      <div>
        <p class="text-xs font-semibold uppercase tracking-wider text-[#52647B]">
          Project Overview
        </p>

        <h1 class="mt-2 text-2xl font-semibold text-[#14243A]">
          {{ project.project_name }}
        </h1>

        <p class="mt-1 text-sm text-slate-500">
          Project ID: {{ project.name }}
        </p>
      </div>

      <span class="rounded-md bg-[#DCE6F1] px-4 py-2 text-sm font-medium text-[#243B57]">
        {{ project.status }}
      </span>
    </div>

    <div class="mt-8 grid grid-cols-1 gap-6 border-t border-slate-200 pt-6 sm:grid-cols-3">

      <div>
        <p class="text-sm text-slate-500">
          Client
        </p>

        <p class="mt-1 font-medium text-[#14243A]">
          {{ project.client || '-' }}
        </p>
      </div>

      <div>
        <p class="text-sm text-slate-500">
          Start Date
        </p>

        <p class="mt-1 font-medium text-[#14243A]">
          {{ project.start_date || '-' }}
        </p>
      </div>

      <div>
        <p class="text-sm text-slate-500">
          End Date
        </p>

        <p class="mt-1 font-medium text-[#14243A]">
          {{ project.end_date || '-' }}
        </p>
      </div>

    </div>

    <div
      v-if="project.description"
      class="mt-7 border-t border-slate-200 pt-6"
    >
      <h2 class="mb-3 font-semibold text-[#14243A]">
        Project Description
      </h2>

      <div
        class="project-description text-sm leading-7 text-slate-600"
        v-html="project.description"
      ></div>
    </div>

    <div
      v-else
      class="mt-7 border-t border-slate-200 pt-6"
    >
      <h2 class="font-semibold text-[#14243A]">
        Project Description
      </h2>

      <p class="mt-2 text-sm text-slate-500">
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
