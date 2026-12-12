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
			<StatStrip
				:stats="[
					{ label: 'Projects', value: dashboard.data.total_projects ?? 0 },
					{ label: 'Total tasks', value: dashboard.data.total_tasks ?? 0 },
					{ label: 'Completed', value: dashboard.data.completed_tasks ?? 0 },
					{ label: 'Pending', value: dashboard.data.pending_tasks ?? 0 },
				]"
			/>
			<section class="space-y-3">
				<h2 class="text-lg font-semibold text-ink-gray-8">Projects</h2>
				<ProjectsList portal="client" :projects="dashboard.data.projects" />
			</section>
		</template>
	</div>
</template>
