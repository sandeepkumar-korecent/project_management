
<script setup lang="ts">
import { ref } from 'vue'
import { call } from 'frappe-ui'

defineProps<{
  tasks: any[]
}>()

const activeTaskComments = ref('')
const taskComments = ref<Record<string, any[]>>({})
const taskCommentInputs = ref<Record<string, string>>({})
const taskCommentLoading = ref('')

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
    alert('Unable to add task comment. Please try again.')
  } finally {
    taskCommentLoading.value = ''
  }
}
</script>

<template>
  <section class="rounded-lg border border-slate-200 bg-white p-6 shadow-sm">

    <div class="mb-6 flex flex-wrap items-center justify-between gap-3">
      <div>
        <p class="text-xs font-semibold uppercase tracking-wider text-[#52647B]">
          Project Management
        </p>

        <h1 class="mt-2 text-2xl font-semibold text-[#14243A]">
          Tasks & Comments
        </h1>

        <p class="mt-2 text-sm text-slate-500">
          Track task progress and communicate about individual tasks.
        </p>
      </div>

      <span class="rounded-md bg-[#DCE6F1] px-3 py-1.5 text-sm font-medium text-[#243B57]">
        {{ tasks.length }} Tasks
      </span>
    </div>

    <div class="overflow-x-auto">
      <table class="w-full text-left text-sm">

        <thead class="bg-[#F3F5F8] text-xs uppercase tracking-wider text-[#52647B]">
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

            <tr class="border-b border-slate-100">

              <td class="px-4 py-4">
                <p class="font-medium text-[#14243A]">
                  {{ task.task_title }}
                </p>

                <p class="mt-1 text-xs text-slate-400">
                  {{ task.name }}
                </p>

                <button
                  @click="toggleTaskComments(task.name)"
                  class="mt-2 text-xs font-semibold text-[#243B57] hover:underline"
                >
                  {{ activeTaskComments === task.name ? 'Hide Comments' : 'View / Add Comments' }}
                </button>
              </td>

              <td class="px-4 py-4 text-slate-600">
                {{ task.status }}
              </td>

              <td class="px-4 py-4 text-slate-600">
                {{ task.start_date || '-' }}
              </td>

              <td class="px-4 py-4 text-slate-600">
                {{ task.due_date || '-' }}
              </td>

              <td class="min-w-40 px-4 py-4">
                <div class="mb-2 flex justify-between text-xs">
                  <span class="text-slate-500">Progress</span>

                  <span class="font-semibold text-[#243B57]">
                    {{ getProgress(task.progress) }}%
                  </span>
                </div>

                <div class="h-2 w-full overflow-hidden rounded-full bg-[#E8EDF3]">
                  <div
                    class="h-full rounded-full bg-[#243B57]"
                    :style="{ width: getProgress(task.progress) + '%' }"
                  ></div>
                </div>
              </td>

            </tr>

            <tr
              v-if="activeTaskComments === task.name"
              class="border-b border-slate-100 bg-[#F3F5F8]"
            >
              <td colspan="5" class="px-4 py-5">

                <h2 class="mb-4 font-semibold text-[#14243A]">
                  Comments for {{ task.task_title }}
                </h2>

                <div class="space-y-3">

                  <div
                    v-for="comment in (taskComments[task.name] || [])"
                    :key="comment.name"
                    class="rounded-md border border-slate-200 bg-white p-3"
                  >
                    <div class="flex flex-wrap justify-between gap-2">
                      <p class="text-sm font-semibold text-[#14243A]">
                        {{ comment.full_name }}
                      </p>

                      <p class="text-xs text-slate-400">
                        {{ comment.creation }}
                      </p>
                    </div>

                    <p class="mt-2 whitespace-pre-line text-sm text-slate-600">
                      {{ comment.content }}
                    </p>
                  </div>

                  <p
                    v-if="taskComments[task.name]?.length === 0"
                    class="text-sm text-slate-500"
                  >
                    No comments on this task yet.
                  </p>

                </div>

                <div class="mt-4">
                  <textarea
                    v-model="taskCommentInputs[task.name]"
                    rows="2"
                    placeholder="Write a comment about this task..."
                    class="w-full rounded-md border border-slate-300 bg-white p-3 text-sm outline-none focus:border-[#243B57] focus:ring-1 focus:ring-[#243B57]"
                  ></textarea>

                  <button
                    @click="addTaskComment(task.name)"
                    :disabled="taskCommentLoading === task.name"
                    class="mt-3 rounded-md bg-[#14243A] px-4 py-2 text-sm font-medium text-white hover:bg-[#243B57] disabled:opacity-50"
                  >
                    {{ taskCommentLoading === task.name ? 'Posting...' : 'Post Comment' }}
                  </button>
                </div>

              </td>
            </tr>

          </template>

          <tr v-if="tasks.length === 0">
            <td colspan="5" class="px-4 py-8 text-center text-slate-500">
              No tasks found for this project.
            </td>
          </tr>

        </tbody>
      </table>
    </div>

  </section>
</template>
