<script setup lang="ts">
import { Button, Dropdown, Progress, Tooltip, toast, useCall } from "frappe-ui";
import { List, ListCell, ListHeader, ListHeaderCell, ListRow, ListRows } from "frappe-ui/list";
import StatusBadge from "../../../components/StatusBadge.vue";
import EmptyState from "../../../components/EmptyState.vue";
import {
	formatDate,
	portalMethod,
	tableColumns,
	touchSize,
	useProject,
	type Task,
} from "../../../portal";

const { project, reload } = useProject();

const updateStatus = useCall<unknown, { task_name: string; status: string }>({
	url: portalMethod("vendor", "update_task_status"),
	method: "POST",
	immediate: false,
	onSuccess: () => {
		toast.success("Task status updated");
		reload();
	},
	onError: (error) => toast.error(error.message),
});

function statusOptions(task: Task) {
	return ["In Progress", "Blocked", "Completed"]
		.filter((status) => status !== task.status)
		.map((status) => ({
			label: status,
			onClick: () => updateStatus.submit({ task_name: task.name, status }).catch(() => null),
		}));
}
</script>

<template>
	<section v-if="project.data" class="space-y-3">
		<h2 class="text-lg font-semibold text-ink-gray-8">
			My tasks
			<span class="ml-1 text-base font-normal text-ink-gray-5">{{
				project.data.tasks.length
			}}</span>
		</h2>

		<EmptyState
			v-if="!project.data.tasks.length"
			icon="lucide-list-checks"
			title="No tasks assigned to you"
		/>
		<List v-else :columns="tableColumns" :row-height="56">
			<ListHeader>
				<ListHeaderCell>Task</ListHeaderCell>
				<ListHeaderCell>Status</ListHeaderCell>
				<ListHeaderCell class="max-md:hidden">Due</ListHeaderCell>
				<ListHeaderCell class="max-md:hidden">Progress</ListHeaderCell>
			</ListHeader>
			<ListRows :items="project.data.tasks" row-key="name" v-slot="{ item, value }">
				<ListRow :value="value">
					<ListCell>
						<div class="min-w-0">
							<p class="truncate text-base text-ink-gray-8">{{ item.task_title }}</p>
							<p class="mt-1.5 text-sm tabular-nums text-ink-gray-5">
								{{ item.name }}
							</p>
						</div>
					</ListCell>
					<ListCell>
						<Tooltip
							v-if="item.is_submitted"
							text="Already part of a submitted deliverable"
						>
							<StatusBadge :status="item.status" />
						</Tooltip>
						<Dropdown v-else :options="statusOptions(item)">
							<Button
								:label="item.status"
								icon-right="lucide-chevron-down"
								:size="touchSize"
							/>
						</Dropdown>
					</ListCell>
					<ListCell class="text-sm text-ink-gray-7 max-md:hidden">{{
						formatDate(item.due_date)
					}}</ListCell>
					<ListCell class="gap-2 max-md:hidden">
						<Progress :value="item.progress ?? 0" size="sm" class="flex-1" />
						<span class="w-9 text-right text-sm tabular-nums text-ink-gray-5">
							{{ Math.round(item.progress ?? 0) }}%
						</span>
					</ListCell>
				</ListRow>
			</ListRows>
		</List>
	</section>
</template>
