
<script setup lang="ts">
defineProps<{
  tasks: any[]
}>()
</script>

<template>
  <div class="space-y-6">
    <div>
      <h1 class="text-2xl font-semibold text-[#14243A]">
        Project Tasks
      </h1>

      <p class="mt-1 text-sm text-slate-500">
        View the tasks associated with this project.
      </p>
    </div>

    <section class="rounded-lg border border-slate-200 bg-white p-6">
      <div class="mb-5">
        <h2 class="text-lg font-semibold text-[#14243A]">
          All Project Tasks
        </h2>

        <p class="mt-1 text-sm text-slate-500">
          {{ tasks.length }} task(s) found.
        </p>
      </div>

      <div class="overflow-x-auto">
        <table class="w-full text-left text-sm">
          <thead class="border-b bg-slate-50 text-slate-600">
            <tr>
              <th class="px-4 py-3 font-medium">Task</th>
              <th class="px-4 py-3 font-medium">Assigned To</th>
              <th class="px-4 py-3 font-medium">Status</th>
              <th class="px-4 py-3 font-medium">Due Date</th>
              <th class="px-4 py-3 font-medium">Progress</th>
            </tr>
          </thead>

          <tbody>
            <tr
              v-for="task in tasks"
              :key="task.name"
              class="border-b last:border-0"
            >
              <td class="px-4 py-4 font-medium text-[#14243A]">
                {{ task.task_title }}
              </td>

              <td class="px-4 py-4 text-slate-600">
                {{ task.assigned_to || '-' }}
              </td>

              <td class="px-4 py-4 text-slate-600">
                {{ task.status || '-' }}
              </td>

              <td class="px-4 py-4 text-slate-600">
                {{ task.due_date || '-' }}
              </td>

              <td class="px-4 py-4 text-slate-600">
                {{ task.progress || 0 }}%
              </td>
            </tr>

            <tr v-if="tasks.length === 0">
              <td colspan="5" class="px-4 py-8 text-center text-slate-500">
                No tasks found for this project.
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>
  </div>
</template>
