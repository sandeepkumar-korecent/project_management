<script setup lang="ts">
import { reactive, ref } from "vue";
import { Avatar, Button, Dialog, ErrorMessage, FormControl, toast, useCall } from "frappe-ui";
import { List, ListCell, ListRow, ListRows } from "frappe-ui/list";
import EmptyState from "../../../components/EmptyState.vue";
import { portalMethod, useProject } from "../../../portal";

const { project, reload } = useProject();

const inviteOpen = ref(false);
const form = reactive({ full_name: "", email: "" });

const invite = useCall<unknown, { project_name: string; full_name: string; email: string }>({
	url: portalMethod("client", "invite_client_member"),
	method: "POST",
	immediate: false,
	onSuccess: () => {
		toast.success("Member invited");
		form.full_name = "";
		form.email = "";
		reload();
	},
});

async function inviteMember({ close }: { close: () => void }) {
	try {
		await invite.submit({
			project_name: project.data!.project.name,
			full_name: form.full_name.trim(),
			email: form.email.trim(),
		});
		close();
	} catch {
		return;
	}
}
</script>

<template>
	<section v-if="project.data" class="space-y-3">
		<div class="flex items-center justify-between gap-4">
			<h2 class="text-lg font-semibold text-ink-gray-8">
				Members
				<span class="ml-1 text-base font-normal text-ink-gray-5">{{
					project.data.members?.length ?? 0
				}}</span>
			</h2>
			<Button
				label="Invite member"
				icon-left="lucide-user-plus"
				variant="solid"
				theme="gray"
				@click="inviteOpen = true"
			/>
		</div>

		<EmptyState
			v-if="!project.data.members?.length"
			icon="lucide-users"
			title="No members yet"
			description="Invite a client member to collaborate on this project."
		/>
		<List v-else :row-height="56">
			<ListRows :items="project.data.members ?? []" row-key="user" v-slot="{ item, value }">
				<ListRow :value="value">
					<ListCell><Avatar :label="item.full_name || item.user" size="lg" /></ListCell>
					<ListCell>
						<div class="min-w-0">
							<p class="truncate text-base text-ink-gray-8">
								{{ item.full_name || item.user }}
							</p>
							<p class="mt-1.5 truncate text-sm text-ink-gray-5">{{ item.user }}</p>
						</div>
					</ListCell>
					<ListCell class="text-sm text-ink-gray-5">Client member</ListCell>
				</ListRow>
			</ListRows>
		</List>

		<Dialog
			v-model:open="inviteOpen"
			title="Invite member"
			:actions="[
				{
					label: 'Send invite',
					variant: 'solid',
					theme: 'gray',
					disabled: !form.full_name.trim() || !form.email.trim(),
					onClick: inviteMember,
				},
			]"
		>
			<div class="space-y-4">
				<FormControl v-model="form.full_name" label="Full name" required />
				<FormControl v-model="form.email" label="Email" type="email" required />
				<ErrorMessage v-if="invite.error" :message="invite.error.message" />
			</div>
		</Dialog>
	</section>
</template>
