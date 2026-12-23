<script setup lang="ts">
import { ref, watch } from "vue";
import { useRoute, useRouter } from "vue-router";
import { Button } from "frappe-ui";
import { List, ListCell, ListHeader, ListHeaderCell, ListRow, ListRows } from "frappe-ui/list";
import StatusBadge from "../../../components/StatusBadge.vue";
import EmptyState from "../../../components/EmptyState.vue";
import SubmitDeliverableDialog from "../../../components/SubmitDeliverableDialog.vue";
import {
	deliverableColumns,
	formatDate,
	plainText,
	primaryTouchSize,
	touchSize,
	useProject,
	type Deliverable,
} from "../../../portal";
const route = useRoute();
const router = useRouter();
const { project, reload } = useProject();

const dialogOpen = ref(false);
const resubmitting = ref<Deliverable | null>(null);

function openDialog(deliverable: Deliverable | null = null) {
	resubmitting.value = deliverable;
	dialogOpen.value = true;
}

watch(
	() => route.query.submit,
	(submit) => {
		if (submit) {
			openDialog();
			router.replace({ query: {} });
		}
	},
	{ immediate: true }
);
</script>

<template>
	<section v-if="project.data" class="space-y-3">
		<div class="flex flex-col items-start justify-between gap-3 sm:flex-row sm:items-center">
			<h2 class="whitespace-nowrap text-lg font-semibold text-ink-gray-8">
				My deliverables
				<span class="ml-1 text-base font-normal text-ink-gray-5">{{
					project.data.deliverables.length
				}}</span>
			</h2>
			<Button
				class="w-full sm:w-auto"
				label="Submit deliverable"
				icon-left="lucide-upload"
				variant="solid"
				theme="gray"
				:size="primaryTouchSize"
				@click="openDialog()"
			/>
		</div>

		<EmptyState
			v-if="!project.data.deliverables.length"
			icon="lucide-package"
			title="No deliverables yet"
			description="Submit your completed tasks for client review."
		/>
		<List v-else :columns="deliverableColumns('7rem')" :row-height="64">
			<ListHeader>
				<ListHeaderCell>Deliverable</ListHeaderCell>
				<ListHeaderCell class="max-md:hidden">Status</ListHeaderCell>
				<ListHeaderCell class="max-md:hidden">Submitted</ListHeaderCell>
				<ListHeaderCell />
			</ListHeader>
			<ListRows :items="project.data.deliverables" row-key="name" v-slot="{ item, value }">
				<ListRow :value="value">
					<ListCell>
						<div class="min-w-0">
							<p class="truncate text-base text-ink-gray-8">
								{{ item.deliverable_name }}
							</p>
							<div class="mt-1.5 flex min-w-0 items-center gap-2">
								<StatusBadge class="md:hidden" :status="item.status" />
								<p class="truncate text-sm text-ink-gray-5">
									{{ plainText(item.client_feedback) || item.name }}
								</p>
							</div>
						</div>
					</ListCell>
					<ListCell class="max-md:hidden"
						><StatusBadge :status="item.status"
					/></ListCell>
					<ListCell class="text-sm text-ink-gray-7 max-md:hidden">
						{{ formatDate(item.submitted_on) }}
					</ListCell>
					<ListCell class="justify-end gap-1">
						<Button
							v-if="item.file"
							variant="ghost"
							icon="lucide-paperclip"
							:size="touchSize"
							:link="item.file"
							:aria-label="`Open file for ${item.deliverable_name}`"
						/>
						<Button
							v-if="item.status === 'Changes Requested'"
							label="Resubmit"
							:size="touchSize"
							@click="openDialog(item)"
						/>
					</ListCell>
				</ListRow>
			</ListRows>
		</List>

		<SubmitDeliverableDialog
			v-model:open="dialogOpen"
			:project-name="project.data.project.name"
			:tasks="project.data.tasks"
			:resubmit="resubmitting"
			@submitted="reload"
		/>
	</section>
</template>
