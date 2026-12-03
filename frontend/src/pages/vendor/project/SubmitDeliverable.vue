
<script setup lang="ts">
import { ref } from 'vue'
import { call, FileUploader } from 'frappe-ui'

const props = defineProps<{
  project: any
}>()

const emit = defineEmits<{
  updated: []
}>()

const submitting = ref(false)
const errorMessage = ref('')
const successMessage = ref('')

const deliverableName = ref('')
const description = ref('')
const fileUrl = ref('')
const fileName = ref('')

function onFileUploaded(file: any) {
  fileUrl.value = file.file_url
  fileName.value = file.file_name
  errorMessage.value = ''
  successMessage.value = ''
}

async function submitDeliverable() {
  errorMessage.value = ''
  successMessage.value = ''

  if (!deliverableName.value.trim()) {
    errorMessage.value = 'Please enter a deliverable name.'
    return
  }

  if (!fileUrl.value) {
    errorMessage.value = 'Please upload a file.'
    return
  }

  submitting.value = true

  try {
    await call(
      'project_management.api.vendor.submit_deliverable',
      {
        project_name: props.project.name,
        deliverable_name: deliverableName.value,
        description: description.value,
        file_url: fileUrl.value
      }
    )

    successMessage.value = 'Deliverable submitted successfully.'

    deliverableName.value = ''
    description.value = ''
    fileUrl.value = ''
    fileName.value = ''

    emit('updated')
  } catch (error) {
    errorMessage.value = 'Unable to submit deliverable. Please try again.'
  } finally {
    submitting.value = false
  }
}
</script>

<template>
  <div class="space-y-6">
    <div>
      <h1 class="text-2xl font-semibold text-[#14243A]">
        Submit Deliverable
      </h1>

      <p class="mt-1 text-sm text-slate-500">
        Upload your completed work for {{ project.project_name }}.
      </p>
    </div>

    <section class="rounded-lg border border-slate-200 bg-white p-6">
      <div class="max-w-2xl space-y-5">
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
          <label class="mb-2 block text-sm font-medium text-slate-700">
            Upload File
          </label>

          <FileUploader
            doctype="Project"
            :docname="project.name"
            fieldname="description"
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

        <button
          @click="submitDeliverable"
          :disabled="submitting"
          class="rounded-md bg-[#14243A] px-5 py-2.5 text-sm font-medium text-white hover:bg-[#243B57] disabled:cursor-not-allowed disabled:opacity-50"
        >
          {{ submitting ? 'Submitting...' : 'Submit Deliverable' }}
        </button>
      </div>
    </section>
  </div>
</template>
