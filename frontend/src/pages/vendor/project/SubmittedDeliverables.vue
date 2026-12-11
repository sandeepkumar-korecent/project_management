
<script setup lang="ts">
import { ref } from 'vue'
import { Badge, Button } from 'frappe-ui'
import SubmitDeliverable from './SubmitDeliverable.vue'

const props = defineProps<{
  project: any
  tasks: any[]
  deliverables: any[]
}>()

const emit = defineEmits<{
  updated: []
}>()

const selectedDeliverable = ref<any>(null)

function openResubmission(item: any) {
  selectedDeliverable.value = item
}

function closeResubmission() {
  selectedDeliverable.value = null
}

function onUpdated() {
  emit('updated')
}

function getStatusTheme(status: string) {
  if (status === 'Accepted') {
    return 'green'
  }
  if (status === 'Changes Requested') {
    return 'amber'
  }
  if (status === 'Submitted') {
    return 'blue'
  }
  return 'gray'
}
</script>

<template>
  <div v-if="selectedDeliverable">
    <SubmitDeliverable
      :project="project"
      :tasks="tasks"
      :deliverable="selectedDeliverable"
      @updated="onUpdated"
      @back="closeResubmission"
    />
  </div>

  <div v-else class="space-y-6">
    <div>
      <h1 class="text-2xl font-semibold text-ink-gray-9">
        Submitted Deliverables
      </h1>

      <p class="mt-1 text-sm text-ink-gray-5">
        View your submitted work and feedback from the client.
      </p>
    </div>

    <section class="rounded-lg border border-outline-gray-1 bg-white p-6">
      <div class="mb-5">
        <h2 class="text-lg font-semibold text-ink-gray-9">
          Deliverable History
        </h2>

        <p class="mt-1 text-sm text-ink-gray-5">
          {{ deliverables.length }} deliverable(s) submitted.
        </p>
      </div>

      <div v-if="deliverables.length > 0" class="space-y-4">
        <div
          v-for="item in deliverables"
          :key="item.name"
          class="rounded-lg border border-outline-gray-1 p-5"
        >
          <div class="flex flex-wrap items-start justify-between gap-3">
            <div>
              <h3 class="font-semibold text-ink-gray-9">
                {{ item.deliverable_name }}
              </h3>

              <p class="mt-1 text-xs text-ink-gray-5">
                Submitted: {{ item.submitted_on || '-' }}
              </p>
            </div>

            <Badge
              :label="item.status || 'Not specified'"
              :theme="getStatusTheme(item.status)"
            />
          </div>

          <div class="mt-4 border-t border-outline-gray-1 pt-4">
            <a
              v-if="item.file"
              :href="item.file"
              target="_blank"
              rel="noopener noreferrer"
              class="text-sm font-medium text-ink-blue-link hover:underline"
            >
              View Submitted File
            </a>

            <p v-else class="text-sm text-ink-gray-4">
              No file attached.
            </p>
          </div>

          <div
            v-if="item.client_feedback"
            class="mt-4 rounded-md bg-surface-gray-1 p-4"
          >
            <p class="text-xs font-semibold uppercase tracking-wide text-ink-gray-5">
              Client Feedback
            </p>

            <p class="mt-2 whitespace-pre-line text-sm text-ink-gray-7">
              {{ item.client_feedback }}
            </p>
          </div>

          <div
            v-if="item.status === 'Changes Requested'"
            class="mt-4"
          >
            <Button
              label="Resubmit"
              variant="solid"
              theme="blue"
              type="button"
              @click="openResubmission(item)"
            />
          </div>
        </div>
      </div>

      <div
        v-else
        class="py-12 text-center text-sm text-ink-gray-5"
      >
        No deliverables have been submitted for this project yet.
      </div>
    </section>
  </div>
</template>
