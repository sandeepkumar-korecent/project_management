
<script setup lang="ts">
import { ref } from 'vue'
import { Alert, Badge, Button, Textarea, call } from 'frappe-ui'

const props = defineProps<{
  deliverables: any[]
}>()

const emit = defineEmits(['updated'])

const reviewing = ref('')
const reviewMessage = ref('')
const reviewMessageTheme = ref<'red' | 'green'>('red')

function getStatusTheme(status: string) {
  if (status === 'Accepted') {
    return 'green'
  }
  if (status === 'Changes Requested') {
    return 'amber'
  }
  return 'blue'
}

async function reviewDeliverable(item: any, decision: string) {
  reviewMessage.value = ''

  if (
    decision === 'Changes Requested' &&
    !item.new_feedback?.trim()
  ) {
    reviewMessage.value = 'Please enter feedback before requesting changes.'
    reviewMessageTheme.value = 'red'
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
    reviewMessageTheme.value = 'green'
    emit('updated')
  } catch (error) {
    reviewMessage.value = 'Unable to save the review. Please try again.'
    reviewMessageTheme.value = 'red'
  } finally {
    reviewing.value = ''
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
          Deliverables & Review
        </h1>

        <p class="mt-2 text-sm text-ink-gray-5">
          View submitted work, check related tasks and provide your review.
        </p>
      </div>

      <Badge :label="`${deliverables.length} Deliverables`" theme="blue" size="lg" />
    </div>

    <Alert
      v-if="reviewMessage"
      class="mb-5"
      :description="reviewMessage"
      :theme="reviewMessageTheme"
    />

    <div class="space-y-4">
      <div
        v-for="item in deliverables"
        :key="item.name"
        class="rounded-lg border border-outline-gray-1 p-5"
      >
        <div class="flex flex-wrap items-start justify-between gap-3">
          <div>
            <h2 class="font-semibold text-ink-gray-9">
              {{ item.deliverable_name }}
            </h2>

            <p class="mt-1 text-xs text-ink-gray-5">
              Deliverable ID: {{ item.name }}
            </p>

            <p class="mt-1 text-xs text-ink-gray-5">
              Submitted: {{ item.submitted_on || '-' }}
            </p>
          </div>

          <Badge :label="item.status" :theme="getStatusTheme(item.status)" />
        </div>

        <div
          v-if="item.description"
          class="mt-4"
        >
          <h3 class="text-sm font-semibold text-ink-gray-9">
            Description
          </h3>

          <p class="mt-1 whitespace-pre-line text-sm text-ink-gray-6">
            {{ item.description }}
          </p>
        </div>

        <div class="mt-4">
          <h3 class="mb-2 text-sm font-semibold text-ink-gray-9">
            Related Tasks
          </h3>

          <div
            v-if="item.tasks?.length"
            class="space-y-2"
          >
            <div
              v-for="task in item.tasks"
              :key="task.name"
              class="rounded-md border border-outline-gray-1 bg-surface-gray-1 px-3 py-2"
            >
              <p class="text-sm font-medium text-ink-gray-7">
                {{ task.task_title }}
              </p>

              <p class="mt-0.5 text-xs text-ink-gray-5">
                Task ID: {{ task.name }}
              </p>
            </div>
          </div>

          <p v-else class="text-sm text-ink-gray-5">
            No tasks linked to this deliverable.
          </p>
        </div>

        <div v-if="item.file" class="mt-4">
          <a
            :href="item.file"
            target="_blank"
            rel="noopener noreferrer"
            class="text-sm font-medium text-ink-blue-link hover:underline"
          >
            View Submitted File
          </a>
        </div>

        <div
          v-if="item.client_feedback"
          class="mt-4 rounded-md border border-outline-gray-1 bg-surface-gray-1 p-3"
        >
          <p class="text-xs font-semibold text-ink-gray-6">
            Client Feedback
          </p>

          <p class="mt-1 whitespace-pre-line text-sm text-ink-gray-7">
            {{ item.client_feedback }}
          </p>
        </div>

        <div
          v-if="item.status === 'Submitted'"
          class="mt-5 border-t border-outline-gray-1 pt-4"
        >
          <h3 class="mb-2 text-sm font-semibold text-ink-gray-9">
            Review Deliverable
          </h3>

          <Textarea
            v-model="item.new_feedback"
            :rows="3"
            placeholder="Enter feedback here. Feedback is required when requesting changes."
            variant="outline"
            size="md"
            class="w-full"
          />

          <div class="mt-4 flex flex-wrap gap-3">
            <Button
              label="Accept Deliverable"
              variant="solid"
              theme="blue"
              :loading="reviewing === item.name"
              loading-text="Saving..."
              @click="reviewDeliverable(item, 'Accepted')"
            />

            <Button
              label="Request Changes"
              variant="outline"
              theme="gray"
              @click="reviewDeliverable(item, 'Changes Requested')"
              :disabled="reviewing === item.name"
            />
          </div>
        </div>

        <Alert
          v-else-if="item.status === 'Accepted'"
          class="mt-4"
          description="Deliverable accepted."
          theme="green"
        />

        <Alert
          v-else-if="item.status === 'Changes Requested'"
          class="mt-4"
          description="Changes requested. The vendor needs to submit an updated deliverable."
          theme="amber"
        />
      </div>

      <div
        v-if="deliverables.length === 0"
        class="py-8 text-center text-sm text-ink-gray-5"
      >
        No deliverables submitted for this project.
      </div>
    </div>
  </section>
</template>
