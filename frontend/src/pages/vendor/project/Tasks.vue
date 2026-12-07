
<script setup lang="ts">
import { ref } from 'vue'
import { call } from 'frappe-ui'

defineProps<{
  tasks: any[]
}>()

const emit = defineEmits<{
  updated: []
}>()

const selectedStatuses = ref<Record<string, string>>({})
const updatingTask = ref('')
const errorMessage = ref('')
const successMessage = ref('')

function setTaskStatus(taskName: string, event: Event) {
  const target = event.target as HTMLSelectElement
  selectedStatuses.value[taskName] = target.value
  errorMessage.value = ''
  successMessage.value = ''
}

async function updateTaskStatus(task: any) {
  if (task.is_submitted) {
    return
  }

  const status = selectedStatuses.value[task.name] || task.status

  if (status === task.status) {
    return
  }

  updatingTask.value = task.name
  errorMessage.value = ''
  successMessage.value = ''

  try {
    await call('project_management.api.vendor.update_task_status', {
      task_name: task.name,
      status: status
    })

    successMessage.value = 'Task status updated successfully.'
    emit('updated')
  } catch (error) {
    errorMessage.value = 'Unable to update task status. Please try again.'
  } finally {
    updatingTask.value = ''
  }
}
</script>

<template>
  <div class="space-y-6">
    <div>
      <h1 class="text-2xl font-semibold text-[#14243A]">
        Project Tasks
      </h1>

      <p class="mt-1 text-sm text-slate-500">
        View your assigned tasks and update their status.
      </p>
    </div>

    <section class="rounded-lg border border-slate-200 bg-white p-6">
      <div class="mb-5">
        <h2 class="text-lg font-semibold text-[#14243A]">
          Your Assigned Tasks
        </h2>

        <p class="mt-1 text-sm text-slate-500">
          {{ tasks.length }} task(s) found.
        </p>
      </div>

      <div
        v-if="errorMessage"
        class="mb-4 rounded-md border border-red-200 bg-red-50 p-3 text-sm text-red-700"
      >
        {{ errorMessage }}
      </div>

      <div
        v-if="successMessage"
        class="mb-4 rounded-md border border-slate-200 bg-slate-50 p-3 text-sm text-[#243B57]"
      >
        {{ successMessage }}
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
              <th class="px-4 py-3 font-medium">Action</th>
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

                <p
                  v-if="task.is_submitted"
                  class="mt-1 text-xs font-normal text-slate-500"
                >
                  Linked to a submitted Deliverable
                </p>
              </td>

              <td class="px-4 py-4 text-slate-600">
                {{ task.assigned_to || '-' }}
              </td>

              <td class="px-4 py-4">
                <select
                  :value="selectedStatuses[task.name] || task.status"
                  @change="setTaskStatus(task.name, $event)"
                  :disabled="task.is_submitted || updatingTask === task.name"
                  class="rounded-md border border-slate-300 bg-white px-2 py-2 text-sm text-slate-700 disabled:cursor-not-allowed disabled:bg-slate-100 disabled:text-slate-500"
                >
                  <option
                    v-if="task.status === 'Open'"
                    value="Open"
                    disabled
                  >
                    Open
                  </option>
                  <option value="In Progress">In Progress</option>
                  <option value="Blocked">Blocked</option>
                  <option value="Completed">Completed</option>
                </select>
              </td>

              <td class="px-4 py-4 text-slate-600">
                {{ task.due_date || '-' }}
              </td>

              <td class="px-4 py-4 text-slate-600">
                {{ task.progress || 0 }}%
              </td>

              <td class="px-4 py-4">
                <span
                  v-if="task.is_submitted"
                  class="rounded-md bg-slate-100 px-3 py-2 text-xs font-medium text-slate-600"
                >
                  Submitted
                </span>

                <button
                  v-else
                  @click="updateTaskStatus(task)"
                  :disabled="updatingTask === task.name || (selectedStatuses[task.name] || task.status) === task.status"
                  class="rounded-md bg-[#14243A] px-3 py-2 text-xs font-medium text-white hover:bg-[#243B57] disabled:cursor-not-allowed disabled:opacity-50"
                >
                  {{ updatingTask === task.name ? 'Updating...' : 'Update' }}
                </button>
              </td>
            </tr>

            <tr v-if="tasks.length === 0">
              <td colspan="6" class="px-4 py-8 text-center text-slate-500">
                No tasks found for this project.
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>
  </div>
</template>
