<script setup lang="ts">
import { Badge } from "frappe-ui";
import { statusTheme } from "../portal";

defineProps<{ status?: string }>();
</script>

<template>
	<Badge :label="status || 'Not set'" :theme="statusTheme(status)" variant="subtle" />
</template>
