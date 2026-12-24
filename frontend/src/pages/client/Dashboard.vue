<script setup lang="ts">
import { computed } from "vue";
import { Button, ErrorMessage, Progress } from "frappe-ui";
import { BarChart, DonutChart } from "frappe-ui/charts";
import { List, ListCell, ListHeader, ListHeaderCell, ListRow, ListRows } from "frappe-ui/list";
import StatusBadge from "../../components/StatusBadge.vue";
import EmptyState from "../../components/EmptyState.vue";
import PageSkeleton from "../../components/PageSkeleton.vue";
import PortalHeader from "../../components/PortalHeader.vue";
import StatStrip from "../../components/StatStrip.vue";
import ProjectsList from "../../components/ProjectsList.vue";
import { deliverableColumns, formatDate, tableColumns, useDashboard } from "../../portal";

const dashboard = useDashboard();

const statusColors: Record<string, string> = {
	Completed: "var(--chart-categorical-4)",
	"In Progress": "var(--chart-categorical-2)",
	Open: "var(--ink-gray-3)",
	Blocked: "var(--chart-categorical-10)",
};

const completedPercent = computed(() => {
	const total = dashboard.data?.total_tasks ?? 0;
	return total ? Math.round(((dashboard.data?.completed_tasks ?? 0) / total) * 100) : 0;
});

const completion = computed(() => [
	{ status: "Completed", count: dashboard.data?.completed_tasks ?? 0 },
	{ status: "Pending", count: dashboard.data?.pending_tasks ?? 0 },
]);

const projectNames = computed(() =>
	Object.fromEntries(
		(dashboard.data?.projects ?? []).map((project) => [project.name, project.project_name])
	)
);

const statuses = computed(() => [
	...new Set((dashboard.data?.tasks ?? []).map((task) => task.status)),
]);

const tasksByProject = computed(() => {
	const rows: Record<string, Record<string, any>> = {};
	dashboard.data?.tasks.forEach((task) => {
		const name = projectNames.value[task.project ?? ""] ?? task.project ?? "No project";
		rows[name] ??= { project: name };
		rows[name][task.status] = (rows[name][task.status] ?? 0) + 1;
	});
	return Object.values(rows);
});

const seriesConfig = computed(() =>
	Object.fromEntries(
		statuses.value.map((status) => [status, { label: status, color: statusColors[status] }])
	)
);

const tasksSubtitle = computed(() => {
	const shown = dashboard.data?.tasks.length ?? 0;
	return shown < (dashboard.data?.total_tasks ?? 0)
		? `Latest ${shown} updated tasks`
		: "By status";
});
</script>

<template>
	<PortalHeader :crumbs="[{ label: 'Dashboard', route: '/client/dashboard' }]">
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
				<h1 class="text-xl font-semibold text-ink-gray-9">Your project overview</h1>
				<p class="text-sm text-ink-gray-6">
					Track your projects, tasks, and upcoming work in one place.
				</p>
			</section>

			<StatStrip
				:stats="[
					{
						label: 'Projects',
						value: dashboard.data.total_projects ?? 0,
						icon: 'lucide-folder-kanban',
					},
					{
						label: 'Total tasks',
						value: dashboard.data.total_tasks ?? 0,
						icon: 'lucide-list-checks',
					},
					{
						label: 'Completed',
						value: dashboard.data.completed_tasks ?? 0,
						icon: 'lucide-circle-check',
						percent: completedPercent,
					},
					{
						label: 'Pending',
						value: dashboard.data.pending_tasks ?? 0,
						icon: 'lucide-clock-3',
					},
				]"
			/>
			<div v-if="dashboard.data.total_tasks" class="grid gap-4 lg:grid-cols-2">
				<div class="h-80 min-w-0">
					<DonutChart
						title="Task completion"
						subtitle="Completed compared with pending"
						:data="completion"
						category="status"
						value="count"
						center-label="Tasks"
						:colors="{
							Completed: 'var(--chart-categorical-4)',
							Pending: 'var(--ink-gray-3)',
						}"
					/>
				</div>
				<div class="h-80 min-w-0">
					<BarChart
						title="Tasks by project"
						:subtitle="tasksSubtitle"
						:data="tasksByProject"
						x="project"
						:y="statuses"
						:series-config="seriesConfig"
						:y-axis="{ integer: true }"
						stacked
						horizontal
					/>
				</div>
			</div>

			<section class="space-y-3">
				<h2 class="text-lg font-semibold text-ink-gray-8">Projects</h2>
				<ProjectsList portal="client" :projects="dashboard.data.projects" />
			</section>

			<section class="space-y-3">
				<h2 class="text-lg font-semibold text-ink-gray-8">Recent tasks</h2>
				<EmptyState
					v-if="!dashboard.data.tasks.length"
					icon="lucide-list-checks"
					title="No tasks yet"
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
						<ListRow :value="value" :route="`/client/project/${item.project}/tasks`">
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
				<h2 class="text-lg font-semibold text-ink-gray-8">Recent deliverables</h2>
				<EmptyState
					v-if="!dashboard.data.deliverables.length"
					icon="lucide-package"
					title="No deliverables yet"
				/>
				<List
					v-else
					:columns="deliverableColumns('2rem')"
					:row-height="56"
					class="-mx-3 list-row-px-3"
				>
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
						<ListRow
							:value="value"
							:route="`/client/project/${item.project}/deliverables`"
						>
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
							<ListCell />
						</ListRow>
					</ListRows>
				</List>
			</section>
		</div>
	</div>
</template>
