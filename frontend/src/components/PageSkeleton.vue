<script setup lang="ts">
import { Skeleton } from "frappe-ui";
</script>

<template>
	<div class="space-y-4" role="status" aria-label="Loading">
		<div class="grid grid-cols-2 gap-3 sm:grid-cols-4 sm:gap-4">
			<Skeleton v-for="card in 4" :key="card" class="h-28" />
		</div>
		<Skeleton v-for="row in 4" :key="row" class="h-14" />
	</div>
</template>
