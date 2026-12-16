
<script setup lang="ts">
import { ref } from 'vue'
import { Alert, Badge, Button, FormControl, call } from 'frappe-ui'

const props = defineProps<{
  project: any
  members: any[]
}>()

const emit = defineEmits(['updated'])

const fullName = ref('')
const email = ref('')
const inviting = ref(false)
const inviteMessage = ref('')
const inviteErrorMessage = ref('')

async function inviteMember() {
  inviteMessage.value = ''
  inviteErrorMessage.value = ''

  if (!fullName.value.trim()) {
    inviteErrorMessage.value = 'Please enter the member name.'
    return
  }

  if (!email.value.trim()) {
    inviteErrorMessage.value = 'Please enter the member email.'
    return
  }

  inviting.value = true

  try {
    await call(
      'project_management.api.client.invite_client_member',
      {
        project_name: props.project.name,
        full_name: fullName.value.trim(),
        email: email.value.trim()
      }
    )

    fullName.value = ''
    email.value = ''

    emit('updated')
    inviteMessage.value = 'Client team member invited successfully.'
  } catch (error: any) {
    inviteErrorMessage.value =
      error?.messages?.[0] ||
      error?.message ||
      'Unable to invite this member. Please try again.'
  } finally {
    inviting.value = false
  }
}
</script>

<template>
  <div class="space-y-6">

    <section>
      <p class="text-xs font-semibold uppercase tracking-wider text-ink-gray-6">
        Project Management
      </p>

      <h1 class="mt-2 text-2xl font-semibold text-ink-gray-9">
        Client Team Members
      </h1>

      <p class="mt-2 text-sm text-ink-gray-5">
        Manage the people who can access and monitor this project.
      </p>
    </section>

    <section class="rounded-lg border border-outline-gray-1 bg-white p-6 shadow-sm">

      <h2 class="text-lg font-semibold text-ink-gray-9">
        Invite New Member
      </h2>

      <p class="mt-1 text-sm text-ink-gray-5">
        Enter the details of the colleague you want to invite.
      </p>

      <div class="mt-6 grid grid-cols-1 gap-5 sm:grid-cols-2">

        <div>
          <FormControl
            v-model="fullName"
            label="Full Name"
            type="text"
            placeholder="Enter full name"
            variant="outline"
            size="md"
          />
        </div>

        <div>
          <FormControl
            v-model="email"
            label="Email Address"
            type="email"
            placeholder="Enter email address"
            variant="outline"
            size="md"
          />
        </div>

      </div>

      <Button
        label="Invite Member"
        variant="solid"
        theme="blue"
        :loading="inviting"
        loading-text="Inviting..."
        @click="inviteMember"
        class="mt-5"
      />

      <Alert
        v-if="inviteMessage"
        class="mt-4"
        :description="inviteMessage"
        theme="green"
      />

      <Alert
        v-if="inviteErrorMessage"
        class="mt-4"
        :description="inviteErrorMessage"
        theme="red"
      />

    </section>

    <section class="rounded-lg border border-outline-gray-1 bg-white p-6 shadow-sm">

      <div class="mb-5 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 class="text-lg font-semibold text-ink-gray-9">
            Existing Members
          </h2>

          <p class="mt-1 text-sm text-ink-gray-5">
            Members who currently have access to this project.
          </p>
        </div>

        <Badge :label="`${members.length} Members`" theme="blue" size="lg" />
      </div>

      <div class="space-y-3">

        <div
          v-for="member in members"
          :key="member.user"
          class="flex flex-wrap items-center justify-between gap-3 rounded-md border border-outline-gray-1 p-4"
        >
          <div>
            <p class="font-medium text-ink-gray-9">
              {{ member.full_name || member.user }}
            </p>

            <p class="mt-1 text-sm text-ink-gray-5">
              {{ member.user }}
            </p>
          </div>

          <Badge label="Project Member" theme="blue" />
        </div>

        <div
          v-if="members.length === 0"
          class="py-8 text-center text-sm text-ink-gray-5"
        >
          No additional client members have been added yet.
        </div>

      </div>

    </section>

  </div>
</template>
