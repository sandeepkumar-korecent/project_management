<script setup lang="ts">
import StatusBadge from "../../components/StatusBadge.vue";
import { formatDate, useProject } from "../../portal";

const { project } = useProject();
</script>

<template>
	<div v-if="project.data" class="space-y-8">
		<section class="space-y-3">
			<h2 class="text-lg font-semibold text-ink-gray-8">Details</h2>
			<dl class="divide-y divide-outline-gray-1">
				<div
					class="grid grid-cols-[6rem_minmax(0,1fr)] items-center gap-3 py-3 sm:grid-cols-[8rem_minmax(0,1fr)] sm:gap-4"
				>
					<dt class="text-sm text-ink-gray-6">Project ID</dt>
					<dd class="min-w-0 break-words text-base tabular-nums text-ink-gray-8">
						{{ project.data.project.name }}
					</dd>
				</div>
				<div
					class="grid grid-cols-[6rem_minmax(0,1fr)] items-center gap-3 py-3 sm:grid-cols-[8rem_minmax(0,1fr)] sm:gap-4"
				>
					<dt class="text-sm text-ink-gray-6">Status</dt>
					<dd><StatusBadge :status="project.data.project.status" /></dd>
				</div>
				<div
					class="grid grid-cols-[6rem_minmax(0,1fr)] items-center gap-3 py-3 sm:grid-cols-[8rem_minmax(0,1fr)] sm:gap-4"
				>
					<dt class="text-sm text-ink-gray-6">Client</dt>
					<dd class="min-w-0 break-words text-base text-ink-gray-8">
						{{ project.data.project.client || "—" }}
					</dd>
				</div>
				<div
					class="grid grid-cols-[6rem_minmax(0,1fr)] items-center gap-3 py-3 sm:grid-cols-[8rem_minmax(0,1fr)] sm:gap-4"
				>
					<dt class="text-sm text-ink-gray-6">Start date</dt>
					<dd class="text-base text-ink-gray-8">
						{{ formatDate(project.data.project.start_date) }}
					</dd>
				</div>
				<div
					class="grid grid-cols-[6rem_minmax(0,1fr)] items-center gap-3 py-3 sm:grid-cols-[8rem_minmax(0,1fr)] sm:gap-4"
				>
					<dt class="text-sm text-ink-gray-6">End date</dt>
					<dd class="text-base text-ink-gray-8">
						{{ formatDate(project.data.project.end_date) }}
					</dd>
				</div>
			</dl>
		</section>

		<section v-if="project.data.project.description" class="space-y-3">
			<h2 class="text-lg font-semibold text-ink-gray-8">Description</h2>
			<div class="text-p-base text-ink-gray-7" v-html="project.data.project.description" />
		</section>
	</div>
</template>
