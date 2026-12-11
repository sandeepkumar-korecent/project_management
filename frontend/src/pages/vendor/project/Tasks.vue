
<script setup lang="ts">
import { ref } from 'vue'
import { Alert, Badge, Button, Select, call } from 'frappe-ui'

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

const taskStatusOptions = [
  { label: 'In Progress', value: 'In Progress' },
  { label: 'Blocked', value: 'Blocked' },
  { label: 'Completed', value: 'Completed' }
]

function getTaskStatusOptions(task: any) {
  return task.status === 'Open'
    ? [{ label: 'Open', value: 'Open', disabled: true }, ...taskStatusOptions]
    : taskStatusOptions
}

function setTaskStatus(taskName: string, status: string | number | null | undefined) {
  if (status === null || status === undefined) {
    return
  }

  selectedStatuses.value[taskName] = String(status)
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
      <h1 class="text-2xl font-semibold text-ink-gray-9">
        Project Tasks
      </h1>

      <p class="mt-1 text-sm text-ink-gray-5">
        View your assigned tasks and update their status.
      </p>
    </div>

    <section class="rounded-lg border border-outline-gray-1 bg-white p-6">
      <div class="mb-5">
        <h2 class="text-lg font-semibold text-ink-gray-9">
          Your Assigned Tasks
        </h2>

        <p class="mt-1 text-sm text-ink-gray-5">
          {{ tasks.length }} task(s) found.
        </p>
      </div>

      <Alert
        v-if="errorMessage"
        class="mb-4"
        :description="errorMessage"
        theme="red"
      />

      <Alert
        v-if="successMessage"
        class="mb-4"
        :description="successMessage"
        theme="green"
      />

      <div class="overflow-x-auto">
        <table class="w-full text-left text-sm">
          <thead class="border-b bg-surface-gray-1 text-ink-gray-6">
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
              <td class="px-4 py-4 font-medium text-ink-gray-9">
                {{ task.task_title }}

                <p
                  v-if="task.is_submitted"
                  class="mt-1 text-xs font-normal text-ink-gray-5"
                >
                  Linked to a submitted Deliverable
                </p>
              </td>

              <td class="px-4 py-4 text-ink-gray-6">
                {{ task.assigned_to || '-' }}
              </td>

              <td class="px-4 py-4">
                <Select
                  :model-value="selectedStatuses[task.name] || task.status"
                  :options="getTaskStatusOptions(task)"
                  :disabled="task.is_submitted || updatingTask === task.name"
                  variant="outline"
                  size="sm"
                  @update:model-value="setTaskStatus(task.name, $event)"
                />
              </td>

              <td class="px-4 py-4 text-ink-gray-6">
                {{ task.due_date || '-' }}
              </td>

              <td class="px-4 py-4 text-ink-gray-6">
                {{ task.progress || 0 }}%
              </td>

              <td class="px-4 py-4">
                <Badge
                  v-if="task.is_submitted"
                  label="Submitted"
                  theme="gray"
                />

                <Button
                  v-else
                  label="Update"
                  variant="solid"
                  theme="blue"
                  size="sm"
                  :loading="updatingTask === task.name"
                  loading-text="Updating..."
                  :disabled="(selectedStatuses[task.name] || task.status) === task.status"
                  @click="updateTaskStatus(task)"
                />
              </td>
            </tr>

            <tr v-if="tasks.length === 0">
              <td colspan="6" class="px-4 py-8 text-center text-ink-gray-5">
                No tasks found for this project.
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>
  </div>
</template>
