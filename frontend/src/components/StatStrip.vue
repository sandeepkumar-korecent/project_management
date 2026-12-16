<script setup lang="ts">
defineProps<{ stats: { label: string; value: number }[] }>();
</script>

<template>
	<div
		class="grid grid-cols-2 rounded-5 border border-outline-gray-1 sm:grid-cols-4 sm:divide-x sm:divide-outline-gray-2"
	>
		<div v-for="stat in stats" :key="stat.label" class="space-y-2 px-5 py-4">
			<p class="text-sm text-ink-gray-5">{{ stat.label }}</p>
			<p class="text-2xl font-semibold tabular-nums text-ink-gray-9">{{ stat.value }}</p>
		</div>
	</div>
</template>
