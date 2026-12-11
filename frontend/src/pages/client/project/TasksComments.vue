
<script setup lang="ts">
import { ref } from 'vue'
import { Alert, Badge, Button, Progress, Textarea, call } from 'frappe-ui'

defineProps<{
  tasks: any[]
}>()

const activeTaskComments = ref('')
const taskComments = ref<Record<string, any[]>>({})
const taskCommentInputs = ref<Record<string, string>>({})
const taskCommentLoading = ref('')
const taskCommentError = ref('')

function getProgress(progress: number) {
  if (!progress) {
    return 0
  }
  return Math.min(100, Math.max(0, progress))
}

async function toggleTaskComments(taskName: string) {
  if (activeTaskComments.value === taskName) {
    activeTaskComments.value = ''
    return
  }

  activeTaskComments.value = taskName

  if (taskComments.value[taskName]) {
    return
  }

  try {
    const response = await call(
      'project_management.api.client.get_comments',
      {
        reference_doctype: 'Task',
        reference_name: taskName
      }
    )

    taskComments.value[taskName] = response || []
  } catch (error) {
    taskComments.value[taskName] = []
  }
}

async function addTaskComment(taskName: string) {
  const content = taskCommentInputs.value[taskName] || ''

  if (!content.trim()) {
    return
  }

  taskCommentError.value = ''
  taskCommentLoading.value = taskName

  try {
    await call(
      'project_management.api.client.add_comment',
      {
        reference_doctype: 'Task',
        reference_name: taskName,
        content: content.trim()
      }
    )

    taskCommentInputs.value[taskName] = ''

    const response = await call(
      'project_management.api.client.get_comments',
      {
        reference_doctype: 'Task',
        reference_name: taskName
      }
    )

    taskComments.value[taskName] = response || []
  } catch (error) {
    taskCommentError.value = 'Unable to add task comment. Please try again.'
  } finally {
    taskCommentLoading.value = ''
  }
}
</script>

<template>
  <section class="rounded-lg border border-outline-gray-1 bg-white p-6 shadow-sm">

    <div class="mb-6 flex flex-wrap items-center justify-between gap-3">
      <div>
        <p class="text-xs font-semibold uppercase tracking-wider text-ink-gray-6">
          Project Management
        </p>

        <h1 class="mt-2 text-2xl font-semibold text-ink-gray-9">
          Tasks & Comments
        </h1>

        <p class="mt-2 text-sm text-ink-gray-5">
          Track task progress and communicate about individual tasks.
        </p>
      </div>

      <Badge :label="`${tasks.length} Tasks`" theme="blue" size="lg" />
    </div>

    <div class="overflow-x-auto">
      <table class="w-full text-left text-sm">

        <thead class="bg-surface-gray-1 text-xs uppercase tracking-wider text-ink-gray-6">
          <tr>
            <th class="px-4 py-3 font-semibold">Task</th>
            <th class="px-4 py-3 font-semibold">Status</th>
            <th class="px-4 py-3 font-semibold">Start Date</th>
            <th class="px-4 py-3 font-semibold">Due Date</th>
            <th class="px-4 py-3 font-semibold">Progress</th>
          </tr>
        </thead>

        <tbody>

          <template v-for="task in tasks" :key="task.name">

            <tr class="border-b border-outline-gray-1">

              <td class="px-4 py-4">
                <p class="font-medium text-ink-gray-9">
                  {{ task.task_title }}
                </p>

                <p class="mt-1 text-xs text-ink-gray-4">
                  {{ task.name }}
                </p>

                <Button
                  :label="activeTaskComments === task.name ? 'Hide Comments' : 'View / Add Comments'"
                  @click="toggleTaskComments(task.name)"
                  class="mt-2"
                  variant="ghost"
                  theme="blue"
                  size="sm"
                />
              </td>

              <td class="px-4 py-4">
                <Badge :label="task.status" theme="blue" />
              </td>

              <td class="px-4 py-4 text-ink-gray-6">
                {{ task.start_date || '-' }}
              </td>

              <td class="px-4 py-4 text-ink-gray-6">
                {{ task.due_date || '-' }}
              </td>

              <td class="min-w-40 px-4 py-4">
                <div class="mb-2 flex justify-between text-xs">
                  <span class="text-ink-gray-5">Progress</span>

                  <span class="font-semibold text-ink-blue-link">
                    {{ getProgress(task.progress) }}%
                  </span>
                </div>

                <Progress
                  :value="getProgress(task.progress)"
                  label="Progress"
                  size="lg"
                />
              </td>

            </tr>

            <tr
              v-if="activeTaskComments === task.name"
              class="border-b border-outline-gray-1 bg-surface-gray-1"
            >
              <td colspan="5" class="px-4 py-5">

                <h2 class="mb-4 font-semibold text-ink-gray-9">
                  Comments for {{ task.task_title }}
                </h2>

                <div class="space-y-3">

                  <div
                    v-for="comment in (taskComments[task.name] || [])"
                    :key="comment.name"
                    class="rounded-md border border-outline-gray-1 bg-white p-3"
                  >
                    <div class="flex flex-wrap justify-between gap-2">
                      <p class="text-sm font-semibold text-ink-gray-9">
                        {{ comment.full_name }}
                      </p>

                      <p class="text-xs text-ink-gray-4">
                        {{ comment.creation }}
                      </p>
                    </div>

                    <p class="mt-2 whitespace-pre-line text-sm text-ink-gray-6">
                      {{ comment.content }}
                    </p>
                  </div>

                  <Alert
                    v-if="taskCommentError"
                    :description="taskCommentError"
                    theme="red"
                  />

                  <p
                    v-if="taskComments[task.name]?.length === 0"
                    class="text-sm text-ink-gray-5"
                  >
                    No comments on this task yet.
                  </p>

                </div>

                <div class="mt-4">
                  <Textarea
                    v-model="taskCommentInputs[task.name]"
                    variant="outline"
                    size="md"
                    :rows="2"
                    placeholder="Write a comment about this task..."
                    class="w-full bg-white"
                  />

                  <Button
                    label="Post Comment"
                    variant="solid"
                    theme="blue"
                    :loading="taskCommentLoading === task.name"
                    loading-text="Posting..."
                    @click="addTaskComment(task.name)"
                    class="mt-3"
                  />
                </div>

              </td>
            </tr>

          </template>

          <tr v-if="tasks.length === 0">
            <td colspan="5" class="px-4 py-8 text-center text-ink-gray-5">
              No tasks found for this project.
            </td>
          </tr>

        </tbody>
      </table>
    </div>

  </section>
</template>
