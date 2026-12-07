
<script setup lang="ts">
import { ref } from 'vue'
import { call } from 'frappe-ui'

const props = defineProps<{
  deliverables: any[]
}>()

const emit = defineEmits(['updated'])

const reviewing = ref('')
const reviewMessage = ref('')

async function reviewDeliverable(item: any, decision: string) {
  reviewMessage.value = ''

  if (
    decision === 'Changes Requested' &&
    !item.new_feedback?.trim()
  ) {
    reviewMessage.value = 'Please enter feedback before requesting changes.'
    return
  }

  reviewing.value = item.name

  try {
    await call(
      'project_management.api.client.review_deliverable',
      {
        deliverable_name: item.name,
        decision,
        feedback: item.new_feedback || ''
      }
    )

    reviewMessage.value = 'Deliverable review saved successfully.'
    emit('updated')
  } catch (error) {
    reviewMessage.value = 'Unable to save the review. Please try again.'
  } finally {
    reviewing.value = ''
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
          Deliverables & Review
        </h1>

        <p class="mt-2 text-sm text-slate-500">
          View submitted work, check related tasks and provide your review.
        </p>
      </div>

      <span class="rounded-md bg-[#DCE6F1] px-3 py-1.5 text-sm font-medium text-[#243B57]">
        {{ deliverables.length }} Deliverables
      </span>
    </div>

    <div
      v-if="reviewMessage"
      class="mb-5 rounded-md border border-slate-200 bg-[#F3F5F8] p-3 text-sm text-[#243B57]"
    >
      {{ reviewMessage }}
    </div>

    <div class="space-y-4">
      <div
        v-for="item in deliverables"
        :key="item.name"
        class="rounded-lg border border-slate-200 p-5"
      >
        <div class="flex flex-wrap items-start justify-between gap-3">
          <div>
            <h2 class="font-semibold text-[#14243A]">
              {{ item.deliverable_name }}
            </h2>

            <p class="mt-1 text-xs text-slate-500">
              Deliverable ID: {{ item.name }}
            </p>

            <p class="mt-1 text-xs text-slate-500">
              Submitted: {{ item.submitted_on || '-' }}
            </p>
          </div>

          <span class="rounded-md bg-[#DCE6F1] px-3 py-1 text-xs font-medium text-[#243B57]">
            {{ item.status }}
          </span>
        </div>

        <div
          v-if="item.description"
          class="mt-4"
        >
          <h3 class="text-sm font-semibold text-[#14243A]">
            Description
          </h3>

          <p class="mt-1 whitespace-pre-line text-sm text-slate-600">
            {{ item.description }}
          </p>
        </div>

        <div class="mt-4">
          <h3 class="mb-2 text-sm font-semibold text-[#14243A]">
            Related Tasks
          </h3>

          <div
            v-if="item.tasks?.length"
            class="space-y-2"
          >
            <div
              v-for="task in item.tasks"
              :key="task.name"
              class="rounded-md border border-slate-200 bg-slate-50 px-3 py-2"
            >
              <p class="text-sm font-medium text-slate-700">
                {{ task.task_title }}
              </p>

              <p class="mt-0.5 text-xs text-slate-500">
                Task ID: {{ task.name }}
              </p>
            </div>
          </div>

          <p v-else class="text-sm text-slate-500">
            No tasks linked to this deliverable.
          </p>
        </div>

        <div v-if="item.file" class="mt-4">
          <a
            :href="item.file"
            target="_blank"
            rel="noopener noreferrer"
            class="text-sm font-medium text-[#243B57] hover:underline"
          >
            View Submitted File
          </a>
        </div>

        <div
          v-if="item.client_feedback"
          class="mt-4 rounded-md border border-slate-200 bg-[#F3F5F8] p-3"
        >
          <p class="text-xs font-semibold text-[#52647B]">
            Client Feedback
          </p>

          <p class="mt-1 whitespace-pre-line text-sm text-slate-700">
            {{ item.client_feedback }}
          </p>
        </div>

        <div
          v-if="item.status === 'Submitted'"
          class="mt-5 border-t border-slate-200 pt-4"
        >
          <h3 class="mb-2 text-sm font-semibold text-[#14243A]">
            Review Deliverable
          </h3>

          <textarea
            v-model="item.new_feedback"
            rows="3"
            placeholder="Enter feedback here. Feedback is required when requesting changes."
            class="w-full rounded-md border border-slate-300 p-3 text-sm outline-none focus:border-[#243B57] focus:ring-1 focus:ring-[#243B57]"
          ></textarea>

          <div class="mt-4 flex flex-wrap gap-3">
            <button
              @click="reviewDeliverable(item, 'Accepted')"
              :disabled="reviewing === item.name"
              class="rounded-md bg-[#14243A] px-5 py-2 text-sm font-medium text-white hover:bg-[#243B57] disabled:cursor-not-allowed disabled:opacity-50"
            >
              {{ reviewing === item.name ? 'Saving...' : 'Accept Deliverable' }}
            </button>

            <button
              @click="reviewDeliverable(item, 'Changes Requested')"
              :disabled="reviewing === item.name"
              class="rounded-md border border-[#243B57] px-5 py-2 text-sm font-medium text-[#243B57] hover:bg-[#DCE6F1] disabled:cursor-not-allowed disabled:opacity-50"
            >
              Request Changes
            </button>
          </div>
        </div>

        <div
          v-else-if="item.status === 'Accepted'"
          class="mt-4 rounded-md bg-[#DCE6F1] p-3 text-sm font-medium text-[#243B57]"
        >
          Deliverable accepted.
        </div>

        <div
          v-else-if="item.status === 'Changes Requested'"
          class="mt-4 rounded-md bg-[#E8EDF3] p-3 text-sm text-[#243B57]"
        >
          Changes requested. The vendor needs to submit an updated deliverable.
        </div>
      </div>

      <div
        v-if="deliverables.length === 0"
        class="py-8 text-center text-sm text-slate-500"
      >
        No deliverables submitted for this project.
      </div>
    </div>
  </section>
</template>
