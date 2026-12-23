<script setup lang="ts">
import { Button, ErrorMessage, LoadingText } from "frappe-ui";
import PortalHeader from "../../components/PortalHeader.vue";
import StatStrip from "../../components/StatStrip.vue";
import ProjectsList from "../../components/ProjectsList.vue";
import { useDashboard } from "../../portal";

const dashboard = useDashboard();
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
		<LoadingText v-else-if="!dashboard.data" />
		<template v-else>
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
					},
					{
						label: 'Pending',
						value: dashboard.data.pending_tasks ?? 0,
						icon: 'lucide-clock-3',
					},
				]"
			/>
			<section class="space-y-3">
				<h2 class="text-lg font-semibold text-ink-gray-8">Projects</h2>
				<ProjectsList portal="client" :projects="dashboard.data.projects" />
			</section>
		</template>
	</div>
</template>
