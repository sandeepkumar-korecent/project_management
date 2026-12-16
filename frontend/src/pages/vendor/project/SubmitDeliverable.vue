
<script setup lang="ts">
import { ref, computed } from 'vue'
import {
  Alert,
  Button,
  Checkbox,
  FileUploader,
  FormControl,
  call
} from 'frappe-ui'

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

function toggleTaskSelection(taskName: string, selected: boolean | 1 | 0 | undefined) {
  if (selected) {
    if (!selectedTasks.value.includes(taskName)) {
      selectedTasks.value.push(taskName)
    }
    return
  }

  selectedTasks.value = selectedTasks.value.filter(name => name !== taskName)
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
      <h1 class="text-2xl font-semibold text-ink-gray-9">
        {{ isResubmission ? 'Resubmit Deliverable' : 'Submit Deliverable' }}
      </h1>

      <p class="mt-1 text-sm text-ink-gray-5">
        {{ isResubmission
          ? 'Upload the corrected work for ' + project.project_name + '.'
          : 'Upload your completed work for ' + project.project_name + '.'
        }}
      </p>
    </div>

    <section class="rounded-lg border border-outline-gray-1 bg-white p-6">
      <div class="max-w-2xl space-y-5">
        <template v-if="isResubmission">
          <div>
            <label class="mb-2 block text-sm font-medium text-ink-gray-7">
              Deliverable Name
            </label>

            <p class="rounded-md border border-outline-gray-1 bg-surface-gray-1 px-3 py-2.5 text-sm text-ink-gray-7">
              {{ deliverable.deliverable_name }}
            </p>
          </div>

          <div v-if="deliverable.client_feedback">
            <label class="mb-2 block text-sm font-medium text-ink-gray-7">
              Client Feedback
            </label>

            <p class="whitespace-pre-line rounded-md border border-outline-gray-1 bg-surface-gray-1 p-3 text-sm text-ink-gray-7">
              {{ deliverable.client_feedback }}
            </p>
          </div>
        </template>

        <template v-else>
          <div>
            <FormControl
              v-model="deliverableName"
              label="Deliverable Name"
              type="text"
              placeholder="Enter deliverable name"
              variant="outline"
              size="md"
            />
          </div>

          <div>
            <FormControl
              v-model="description"
              label="Description"
              type="textarea"
              rows="4"
              placeholder="Describe your deliverable"
              variant="outline"
              size="md"
            />
          </div>

          <div>
            <label class="mb-3 block text-sm font-medium text-ink-gray-7">
              Select Completed Tasks
            </label>

            <div
              v-if="completedTasks.length"
              class="space-y-3 rounded-md border border-outline-gray-1 p-4"
            >
              <Checkbox
                v-for="task in completedTasks"
                :key="task.name"
                :label="task.task_title"
                :model-value="selectedTasks.includes(task.name)"
                size="md"
                padded
                @update:model-value="toggleTaskSelection(task.name, $event)"
              />
            </div>

            <p
              v-else
              class="rounded-md border border-outline-gray-1 bg-surface-gray-1 p-3 text-sm text-ink-gray-5"
            >
              No completed tasks are available for submission.
            </p>

            <p
              v-if="selectedTasks.length"
              class="mt-2 text-xs text-ink-gray-5"
            >
              {{ selectedTasks.length }} task(s) selected
            </p>
          </div>
        </template>

        <div>
          <p class="mb-2 text-sm font-medium text-ink-gray-7">
            {{ isResubmission ? 'Upload Corrected File' : 'Upload File' }}
          </p>

          <FileUploader
            :file-types="['.pdf', '.doc', '.docx', '.xls', '.xlsx', '.zip', 'image/*']"
            @success="onFileUploaded"
          >
            <template #default="{ uploading, progress, error, openFileSelector }">
              <Button
                :label="uploading ? `Uploading ${progress}%` : 'Choose File'"
                :loading="uploading"
                loading-text="Uploading..."
                @click="openFileSelector"
                variant="outline"
                theme="gray"
              />

              <Alert
                v-if="error"
                class="mt-2"
                :description="error"
                theme="red"
              />
            </template>
          </FileUploader>

          <p v-if="fileName" class="mt-2 text-sm text-ink-gray-6">
            Selected file: {{ fileName }}
          </p>
        </div>

        <Alert
          v-if="errorMessage"
          :description="errorMessage"
          theme="red"
        />

        <Alert
          v-if="successMessage"
          :description="successMessage"
          theme="green"
        />

        <div class="flex flex-wrap gap-3">
          <Button
            :label="submitting
              ? 'Submitting...'
              : isResubmission
                ? 'Resubmit Deliverable'
                : 'Submit Deliverable'"
            :loading="submitting"
            loading-text="Submitting..."
            :disabled="!isResubmission && completedTasks.length === 0"
            variant="solid"
            theme="blue"
            @click="submitDeliverable"
          />

          <Button
            v-if="isResubmission"
            label="Cancel"
            @click="emit('back')"
            :disabled="submitting"
            variant="outline"
            theme="gray"
          />
        </div>
      </div>
    </section>
  </div>
</template>
