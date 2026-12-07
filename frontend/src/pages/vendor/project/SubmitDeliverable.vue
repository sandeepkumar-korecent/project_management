
<script setup lang="ts">
import { ref, computed } from 'vue'
import { call, FileUploader } from 'frappe-ui'

const props = defineProps<{
  project: any
  tasks: any[]
  deliverable?: any
}>()

const emit = defineEmits<{
  updated: []
  back: []
}>()

const submitting = ref(false)
const errorMessage = ref('')
const successMessage = ref('')

const deliverableName = ref('')
const description = ref('')
const fileUrl = ref('')
const fileName = ref('')
const selectedTasks = ref<string[]>([])

const completedTasks = computed(() => {
  return props.tasks.filter((task: any) => {
    return task.status === 'Completed' && !task.is_submitted
  })
})

const isResubmission = computed(() => !!props.deliverable)

function onFileUploaded(file: any) {
  fileUrl.value = file.file_url
  fileName.value = file.file_name
  errorMessage.value = ''
  successMessage.value = ''
}

async function submitDeliverable() {
  errorMessage.value = ''
  successMessage.value = ''

  if (isResubmission.value && !fileUrl.value) {
    errorMessage.value = 'Please upload the corrected file.'
    return
  }

  if (!isResubmission.value && !deliverableName.value.trim()) {
    errorMessage.value = 'Please enter a deliverable name.'
    return
  }

  if (!isResubmission.value && selectedTasks.value.length === 0) {
    errorMessage.value = 'Please select at least one completed task.'
    return
  }

  if (!fileUrl.value) {
    errorMessage.value = 'Please upload a file.'
    return
  }

  submitting.value = true

  try {
    if (isResubmission.value) {
      await call('project_management.api.vendor.resubmit_deliverable', {
        project_name: props.project.name,
        deliverable_name: props.deliverable.name,
        file_url: fileUrl.value
      })

      successMessage.value = 'Deliverable resubmitted successfully.'
    } else {
      await call('project_management.api.vendor.submit_deliverable', {
        project_name: props.project.name,
        deliverable_name: deliverableName.value,
        description: description.value,
        file_url: fileUrl.value,
        task_names: JSON.stringify(selectedTasks.value)
      })

      successMessage.value = 'Deliverable submitted successfully.'

      deliverableName.value = ''
      description.value = ''
      selectedTasks.value = []
    }

    fileUrl.value = ''
    fileName.value = ''

    emit('updated')
    emit('back')
  } catch (error) {
    errorMessage.value = isResubmission.value
      ? 'Unable to resubmit deliverable. Please try again.'
      : 'Unable to submit deliverable. Please try again.'
  } finally {
    submitting.value = false
  }
}
</script>

<template>
  <div class="space-y-6">
    <div>
      <h1 class="text-2xl font-semibold text-[#14243A]">
        {{ isResubmission ? 'Resubmit Deliverable' : 'Submit Deliverable' }}
      </h1>

      <p class="mt-1 text-sm text-slate-500">
        {{ isResubmission
          ? 'Upload the corrected work for ' + project.project_name + '.'
          : 'Upload your completed work for ' + project.project_name + '.'
        }}
      </p>
    </div>

    <section class="rounded-lg border border-slate-200 bg-white p-6">
      <div class="max-w-2xl space-y-5">
        <template v-if="isResubmission">
          <div>
            <label class="mb-2 block text-sm font-medium text-slate-700">
              Deliverable Name
            </label>

            <p class="rounded-md border border-slate-200 bg-slate-50 px-3 py-2.5 text-sm text-slate-700">
              {{ deliverable.deliverable_name }}
            </p>
          </div>

          <div v-if="deliverable.client_feedback">
            <label class="mb-2 block text-sm font-medium text-slate-700">
              Client Feedback
            </label>

            <p class="whitespace-pre-line rounded-md border border-slate-200 bg-slate-50 p-3 text-sm text-slate-700">
              {{ deliverable.client_feedback }}
            </p>
          </div>
        </template>

        <template v-else>
          <div>
            <label class="mb-2 block text-sm font-medium text-slate-700">
              Deliverable Name
            </label>

            <input
              v-model="deliverableName"
              type="text"
              placeholder="Enter deliverable name"
              class="w-full rounded-md border border-slate-300 px-3 py-2.5 text-sm outline-none focus:border-[#243B57]"
            />
          </div>

          <div>
            <label class="mb-2 block text-sm font-medium text-slate-700">
              Description
            </label>

            <textarea
              v-model="description"
              rows="4"
              placeholder="Describe your deliverable"
              class="w-full rounded-md border border-slate-300 px-3 py-2.5 text-sm outline-none focus:border-[#243B57]"
            ></textarea>
          </div>

          <div>
            <label class="mb-3 block text-sm font-medium text-slate-700">
              Select Completed Tasks
            </label>

            <div
              v-if="completedTasks.length"
              class="space-y-3 rounded-md border border-slate-200 p-4"
            >
              <label
                v-for="task in completedTasks"
                :key="task.name"
                class="flex cursor-pointer items-center gap-3 text-sm text-slate-700"
              >
                <input
                  v-model="selectedTasks"
                  type="checkbox"
                  :value="task.name"
                  class="h-4 w-4 rounded border-slate-300 text-[#243B57] focus:ring-[#243B57]"
                />

                <span>{{ task.task_title }}</span>
              </label>
            </div>

            <p
              v-else
              class="rounded-md border border-slate-200 bg-slate-50 p-3 text-sm text-slate-500"
            >
              No completed tasks are available for submission.
            </p>

            <p
              v-if="selectedTasks.length"
              class="mt-2 text-xs text-slate-500"
            >
              {{ selectedTasks.length }} task(s) selected
            </p>
          </div>
        </template>

        <div>
          <label class="mb-2 block text-sm font-medium text-slate-700">
            {{ isResubmission ? 'Upload Corrected File' : 'Upload File' }}
          </label>

          <FileUploader
            :file-types="['.pdf', '.doc', '.docx', '.xls', '.xlsx', '.zip', 'image/*']"
            @success="onFileUploaded"
          >
            <template #default="{ uploading, progress, error, openFileSelector }">
              <button
                type="button"
                @click="openFileSelector"
                :disabled="uploading"
                class="rounded-md border border-[#243B57] px-4 py-2.5 text-sm font-medium text-[#243B57] hover:bg-[#F3F5F8] disabled:opacity-50"
              >
                {{ uploading ? `Uploading ${progress}%` : 'Choose File' }}
              </button>

              <p v-if="error" class="mt-2 text-sm text-red-600">
                {{ error }}
              </p>
            </template>
          </FileUploader>

          <p v-if="fileName" class="mt-2 text-sm text-slate-600">
            Selected file: {{ fileName }}
          </p>
        </div>

        <div
          v-if="errorMessage"
          class="rounded-md border border-red-200 bg-red-50 p-3 text-sm text-red-700"
        >
          {{ errorMessage }}
        </div>

        <div
          v-if="successMessage"
          class="rounded-md border border-slate-200 bg-slate-50 p-3 text-sm text-[#243B57]"
        >
          {{ successMessage }}
        </div>

        <div class="flex flex-wrap gap-3">
          <button
            @click="submitDeliverable"
            :disabled="submitting || (!isResubmission && completedTasks.length === 0)"
            class="rounded-md bg-[#14243A] px-5 py-2.5 text-sm font-medium text-white hover:bg-[#243B57] disabled:cursor-not-allowed disabled:opacity-50"
          >
            {{ submitting
              ? 'Submitting...'
              : isResubmission
                ? 'Resubmit Deliverable'
                : 'Submit Deliverable'
            }}
          </button>

          <button
            v-if="isResubmission"
            type="button"
            @click="emit('back')"
            :disabled="submitting"
            class="rounded-md border border-slate-300 px-5 py-2.5 text-sm font-medium text-slate-700 hover:bg-slate-50 disabled:opacity-50"
          >
            Cancel
          </button>
        </div>
      </div>
    </section>
  </div>
</template>
