<script setup lang="ts">
import { List, ListCell, ListHeader, ListHeaderCell, ListRow, ListRows } from "frappe-ui/list";
import StatusBadge from "./StatusBadge.vue";
import EmptyState from "./EmptyState.vue";
import { formatDate, tableColumns, type Portal, type Project } from "../portal";

defineProps<{ portal: Portal; projects: Project[] }>();
</script>

<template>
	<EmptyState
		v-if="!projects.length"
		icon="lucide-folder-kanban"
		title="No projects yet"
		description="Projects you are added to will show up here."
	/>
	<List v-else :columns="tableColumns" :row-height="56" class="-mx-3 list-row-px-3">
		<ListHeader>
			<ListHeaderCell>Project</ListHeaderCell>
			<ListHeaderCell>Status</ListHeaderCell>
			<ListHeaderCell class="max-md:hidden">Start</ListHeaderCell>
			<ListHeaderCell class="max-md:hidden">End</ListHeaderCell>
		</ListHeader>
		<ListRows :items="projects" row-key="name" v-slot="{ item, value }">
			<ListRow :value="value" :route="`/${portal}/project/${item.name}`">
				<ListCell>
					<div class="min-w-0">
						<p class="truncate text-base text-ink-gray-8">{{ item.project_name }}</p>
						<p class="mt-1.5 text-sm tabular-nums text-ink-gray-5">{{ item.name }}</p>
					</div>
				</ListCell>
				<ListCell><StatusBadge :status="item.status" /></ListCell>
				<ListCell class="text-sm text-ink-gray-7 max-md:hidden">
					{{ formatDate(item.start_date) }}
				</ListCell>
				<ListCell class="text-sm text-ink-gray-7 max-md:hidden">
					{{ formatDate(item.end_date) }}
				</ListCell>
			</ListRow>
		</ListRows>
	</List>
</template>
