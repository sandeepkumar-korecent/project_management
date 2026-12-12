<script setup lang="ts">
import { ErrorMessage, LoadingText } from "frappe-ui";
import PortalHeader from "../components/PortalHeader.vue";
import ProjectsList from "../components/ProjectsList.vue";
import { useDashboard, type Portal } from "../portal";

defineProps<{ portal: Portal }>();

const dashboard = useDashboard();
</script>

<template>
	<PortalHeader :crumbs="[{ label: 'Projects', route: `/${portal}/projects` }]" />

	<div class="mx-auto max-w-4xl px-3 pb-10 pt-4 sm:px-5">
		<ErrorMessage v-if="dashboard.error" :message="dashboard.error.message" />
		<LoadingText v-else-if="!dashboard.data" />
		<ProjectsList v-else :portal="portal" :projects="dashboard.data.projects" />
	</div>
</template>
