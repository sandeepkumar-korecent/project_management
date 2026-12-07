
<script setup lang="ts">
import { ref } from 'vue'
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
      <h1 class="text-2xl font-semibold text-[#14243A]">
        Submitted Deliverables
      </h1>

      <p class="mt-1 text-sm text-slate-500">
        View your submitted work and feedback from the client.
      </p>
    </div>

    <section class="rounded-lg border border-slate-200 bg-white p-6">
      <div class="mb-5">
        <h2 class="text-lg font-semibold text-[#14243A]">
          Deliverable History
        </h2>

        <p class="mt-1 text-sm text-slate-500">
          {{ deliverables.length }} deliverable(s) submitted.
        </p>
      </div>

      <div v-if="deliverables.length > 0" class="space-y-4">
        <div
          v-for="item in deliverables"
          :key="item.name"
          class="rounded-lg border border-slate-200 p-5"
        >
          <div class="flex flex-wrap items-start justify-between gap-3">
            <div>
              <h3 class="font-semibold text-[#14243A]">
                {{ item.deliverable_name }}
              </h3>

              <p class="mt-1 text-xs text-slate-500">
                Submitted: {{ item.submitted_on || '-' }}
              </p>
            </div>

            <span class="rounded-md bg-[#DCE6F1] px-3 py-1.5 text-xs font-medium text-[#14243A]">
              {{ item.status || 'Not specified' }}
            </span>
          </div>

          <div class="mt-4 border-t border-slate-100 pt-4">
            <a
              v-if="item.file"
              :href="item.file"
              target="_blank"
              rel="noopener noreferrer"
              class="text-sm font-medium text-[#243B57] hover:underline"
            >
              View Submitted File
            </a>

            <p v-else class="text-sm text-slate-400">
              No file attached.
            </p>
          </div>

          <div
            v-if="item.client_feedback"
            class="mt-4 rounded-md bg-[#F3F5F8] p-4"
          >
            <p class="text-xs font-semibold uppercase tracking-wide text-slate-500">
              Client Feedback
            </p>

            <p class="mt-2 whitespace-pre-line text-sm text-slate-700">
              {{ item.client_feedback }}
            </p>
          </div>

          <div
            v-if="item.status === 'Changes Requested'"
            class="mt-4"
          >
            <button
              type="button"
              @click="openResubmission(item)"
              class="rounded-md bg-[#14243A] px-4 py-2.5 text-sm font-medium text-white hover:bg-[#243B57]"
            >
              Resubmit
            </button>
          </div>
        </div>
      </div>

      <div
        v-else
        class="py-12 text-center text-sm text-slate-500"
      >
        No deliverables have been submitted for this project yet.
      </div>
    </section>
  </div>
</template>
