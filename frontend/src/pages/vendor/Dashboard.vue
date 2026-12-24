<script setup lang="ts">
import { computed } from "vue";
import { Button, ErrorMessage, Progress } from "frappe-ui";
import { List, ListCell, ListHeader, ListHeaderCell, ListRow, ListRows } from "frappe-ui/list";
import PageSkeleton from "../../components/PageSkeleton.vue";
import PortalHeader from "../../components/PortalHeader.vue";
import StatStrip from "../../components/StatStrip.vue";
import StatusBadge from "../../components/StatusBadge.vue";
import EmptyState from "../../components/EmptyState.vue";
import ProjectsList from "../../components/ProjectsList.vue";
import { deliverableColumns, formatDate, tableColumns, useDashboard } from "../../portal";

const dashboard = useDashboard();

const projectNames = computed(() =>
	Object.fromEntries(
		(dashboard.data?.projects ?? []).map((project) => [project.name, project.project_name])
	)
);
</script>

<template>
	<PortalHeader :crumbs="[{ label: 'Dashboard', route: '/vendor/dashboard' }]">
		<template #actions="{ compact }">
			<Button
				label="Refresh"
				:icon="compact ? 'lucide-refresh-cw' : undefined"
				:icon-left="compact ? undefined : 'lucide-refresh-cw'"
				:variant="compact ? 'ghost' : 'subtle'"
				:loading="dashboard.loading"
				@click="dashboard.reload()"
			/>
		</template>
	</PortalHeader>

	<div class="mx-auto max-w-4xl space-y-8 px-3 pb-10 pt-6 sm:px-5">
		<ErrorMessage v-if="dashboard.error" :message="dashboard.error.message" />
		<PageSkeleton v-else-if="!dashboard.data" />
		<div v-else class="content-enter space-y-8">
			<section class="space-y-1">
				<p class="text-sm font-medium text-ink-gray-5">PROJECT MANAGEMENT</p>
				<h1 class="text-xl font-semibold text-ink-gray-9">Your work at a glance</h1>
				<p class="text-sm text-ink-gray-6">
					Keep up with assigned tasks, project progress, and submitted deliverables.
				</p>
			</section>

			<StatStrip
				:stats="[
					{
						label: 'Projects',
						value: dashboard.data.summary?.total_projects ?? 0,
						icon: 'lucide-folder-kanban',
					},
					{
						label: 'My tasks',
						value: dashboard.data.summary?.total_tasks ?? 0,
						icon: 'lucide-list-checks',
					},
					{
						label: 'Completed',
						value: dashboard.data.summary?.completed_tasks ?? 0,
						icon: 'lucide-circle-check',
					},
					{
						label: 'Deliverables',
						value: dashboard.data.summary?.total_deliverables ?? 0,
						icon: 'lucide-package',
					},
				]"
			/>

			<section class="space-y-3">
				<h2 class="text-lg font-semibold text-ink-gray-8">Projects</h2>
				<ProjectsList portal="vendor" :projects="dashboard.data.projects" />
			</section>

			<section class="space-y-3">
				<h2 class="text-lg font-semibold text-ink-gray-8">My tasks</h2>
				<EmptyState
					v-if="!dashboard.data.tasks.length"
					icon="lucide-list-checks"
					title="No tasks assigned"
				/>
				<List v-else :columns="tableColumns" :row-height="56" class="-mx-3 list-row-px-3">
					<ListHeader>
						<ListHeaderCell>Task</ListHeaderCell>
						<ListHeaderCell>Status</ListHeaderCell>
						<ListHeaderCell class="max-md:hidden">Due</ListHeaderCell>
						<ListHeaderCell class="max-md:hidden">Progress</ListHeaderCell>
					</ListHeader>
					<ListRows
						:items="dashboard.data.tasks"
						row-key="name"
						v-slot="{ item, value }"
					>
						<ListRow :value="value" :route="`/vendor/project/${item.project}/tasks`">
							<ListCell>
								<div class="min-w-0">
									<p class="truncate text-base text-ink-gray-8">
										{{ item.task_title }}
									</p>
									<p class="mt-1.5 truncate text-sm text-ink-gray-5">
										{{ projectNames[item.project ?? ""] ?? item.project }}
									</p>
								</div>
							</ListCell>
							<ListCell><StatusBadge :status="item.status" /></ListCell>
							<ListCell class="text-sm text-ink-gray-7 max-md:hidden">
								{{ formatDate(item.due_date) }}
							</ListCell>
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

			<section class="space-y-3">
				<h2 class="text-lg font-semibold text-ink-gray-8">My deliverables</h2>
				<EmptyState
					v-if="!dashboard.data.deliverables.length"
					icon="lucide-package"
					title="No deliverables submitted"
				/>
				<List v-else :columns="deliverableColumns('2rem')" :row-height="56">
					<ListHeader>
						<ListHeaderCell>Deliverable</ListHeaderCell>
						<ListHeaderCell class="max-md:hidden">Status</ListHeaderCell>
						<ListHeaderCell class="max-md:hidden">Submitted</ListHeaderCell>
						<ListHeaderCell />
					</ListHeader>
					<ListRows
						:items="dashboard.data.deliverables"
						row-key="name"
						v-slot="{ item, value }"
					>
						<ListRow :value="value">
							<ListCell>
								<div class="min-w-0">
									<p class="truncate text-base text-ink-gray-8">
										{{ item.deliverable_name }}
									</p>
									<div class="mt-1.5 flex min-w-0 items-center gap-2">
										<StatusBadge class="md:hidden" :status="item.status" />
										<p class="truncate text-sm text-ink-gray-5">
											{{ projectNames[item.project ?? ""] ?? item.project }}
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
							<ListCell class="justify-end">
								<Button
									v-if="item.file"
									variant="ghost"
									icon="lucide-paperclip"
									:link="item.file"
									:aria-label="`Open file for ${item.deliverable_name}`"
								/>
							</ListCell>
						</ListRow>
					</ListRows>
				</List>
			</section>
		</div>
	</div>
</template>
