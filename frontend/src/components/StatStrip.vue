<script setup lang="ts">
import { Progress } from "frappe-ui";

defineProps<{ stats: { label: string; value: number; icon?: string; percent?: number }[] }>();
</script>

<template>
	<div class="grid grid-cols-2 gap-3 sm:grid-cols-4 sm:gap-4">
		<div
			v-for="stat in stats"
			:key="stat.label"
			class="stat-card flex min-h-28 items-start justify-between gap-3 rounded-5 border border-outline-gray-1 bg-surface-base p-4 sm:p-5"
		>
			<div class="min-w-0 space-y-2">
				<p class="text-sm leading-5 text-ink-gray-5">{{ stat.label }}</p>
				<p class="text-2xl font-semibold tabular-nums text-ink-gray-9">
					{{ stat.value }}
				</p>
				<Progress
					v-if="stat.percent !== undefined"
					:value="stat.percent"
					size="md"
					class="[&_[role=progressbar]>div]:!bg-[var(--chart-categorical-3)]"
				/>
			</div>
			<span
				v-if="stat.icon"
				class="flex size-9 shrink-0 items-center justify-center rounded-full bg-surface-gray-1 text-ink-gray-6"
			>
				<span :class="[stat.icon, 'size-5']" aria-hidden="true" />
			</span>
		</div>
	</div>
</template>

<style scoped>
.stat-card {
	animation: stat-card-enter 260ms var(--ease-out) both;
}

.stat-card:nth-child(2) {
	animation-delay: 40ms;
}

.stat-card:nth-child(3) {
	animation-delay: 80ms;
}

.stat-card:nth-child(4) {
	animation-delay: 120ms;
}

@keyframes stat-card-enter {
	from {
		opacity: 0;
		transform: translateY(6px);
	}

	to {
		opacity: 1;
		transform: translateY(0);
	}
}

@media (prefers-reduced-motion: reduce) {
	.stat-card {
		animation-name: stat-card-fade;
	}
}

@keyframes stat-card-fade {
	from {
		opacity: 0;
	}
}
</style>
