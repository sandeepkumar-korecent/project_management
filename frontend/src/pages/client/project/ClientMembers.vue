
<script setup lang="ts">
import { ref } from 'vue'
import { call } from 'frappe-ui'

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
      <p class="text-xs font-semibold uppercase tracking-wider text-[#52647B]">
        Project Management
      </p>

      <h1 class="mt-2 text-2xl font-semibold text-[#14243A]">
        Client Team Members
      </h1>

      <p class="mt-2 text-sm text-slate-500">
        Manage the people who can access and monitor this project.
      </p>
    </section>

    <section class="rounded-lg border border-slate-200 bg-white p-6 shadow-sm">

      <h2 class="text-lg font-semibold text-[#14243A]">
        Invite New Member
      </h2>

      <p class="mt-1 text-sm text-slate-500">
        Enter the details of the colleague you want to invite.
      </p>

      <div class="mt-6 grid grid-cols-1 gap-5 sm:grid-cols-2">

        <div>
          <label class="mb-2 block text-sm font-medium text-slate-700">
            Full Name
          </label>

          <input
            v-model="fullName"
            type="text"
            placeholder="Enter full name"
            class="w-full rounded-md border border-slate-300 bg-white px-3 py-2.5 text-sm outline-none focus:border-[#243B57] focus:ring-1 focus:ring-[#243B57]"
          />
        </div>

        <div>
          <label class="mb-2 block text-sm font-medium text-slate-700">
            Email Address
          </label>

          <input
            v-model="email"
            type="email"
            placeholder="Enter email address"
            class="w-full rounded-md border border-slate-300 bg-white px-3 py-2.5 text-sm outline-none focus:border-[#243B57] focus:ring-1 focus:ring-[#243B57]"
          />
        </div>

      </div>

      <button
        @click="inviteMember"
        :disabled="inviting"
        class="mt-5 rounded-md bg-[#14243A] px-5 py-2.5 text-sm font-medium text-white hover:bg-[#243B57] disabled:cursor-not-allowed disabled:opacity-50"
      >
        {{ inviting ? 'Inviting...' : 'Invite Member' }}
      </button>

      <div
        v-if="inviteMessage"
        class="mt-4 rounded-md border border-slate-200 bg-[#F3F5F8] p-3 text-sm text-[#243B57]"
      >
        {{ inviteMessage }}
      </div>

      <div
        v-if="inviteErrorMessage"
        class="mt-4 rounded-md border border-slate-200 bg-[#F3F5F8] p-3 text-sm text-red-700"
      >
        {{ inviteErrorMessage }}
      </div>

    </section>

    <section class="rounded-lg border border-slate-200 bg-white p-6 shadow-sm">

      <div class="mb-5 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 class="text-lg font-semibold text-[#14243A]">
            Existing Members
          </h2>

          <p class="mt-1 text-sm text-slate-500">
            Members who currently have access to this project.
          </p>
        </div>

        <span class="rounded-md bg-[#DCE6F1] px-3 py-1.5 text-sm font-medium text-[#243B57]">
          {{ members.length }} Members
        </span>
      </div>

      <div class="space-y-3">

        <div
          v-for="member in members"
          :key="member.user"
          class="flex flex-wrap items-center justify-between gap-3 rounded-md border border-slate-200 p-4"
        >
          <div>
            <p class="font-medium text-[#14243A]">
              {{ member.full_name || member.user }}
            </p>

            <p class="mt-1 text-sm text-slate-500">
              {{ member.user }}
            </p>
          </div>

          <span class="rounded-md bg-[#DCE6F1] px-3 py-1 text-xs font-medium text-[#243B57]">
            Project Member
          </span>
        </div>

        <div
          v-if="members.length === 0"
          class="py-8 text-center text-sm text-slate-500"
        >
          No additional client members have been added yet.
        </div>

      </div>

    </section>

  </div>
</template>
