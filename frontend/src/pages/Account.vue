<script setup lang="ts">
import { Button, TabButtons, useColorScheme } from "frappe-ui";
import PortalHeader from "../components/PortalHeader.vue";
import { useLogout, type Portal } from "../portal";

defineProps<{ portal: Portal }>();

const { colorScheme, setColorScheme } = useColorScheme();
const themes = [
	{ value: "system", label: "System" },
	{ value: "light", label: "Light" },
	{ value: "dark", label: "Dark" },
];
const logout = useLogout();
const user = window.user;
</script>

<template>
	<PortalHeader :crumbs="[{ label: 'Account', route: `/${portal}/account` }]" />

	<div class="mx-auto max-w-4xl space-y-6 px-3 pb-10 pt-4 sm:px-5">
		<p v-if="user" class="text-sm text-ink-gray-5">Signed in as {{ user }}</p>
		<div class="space-y-2">
			<p class="text-sm text-ink-gray-6">Theme</p>
			<TabButtons
				fluid
				:options="themes"
				:model-value="colorScheme"
				@update:model-value="(value) => setColorScheme(value as 'system' | 'light' | 'dark')"
			/>
		</div>
		<Button
			class="w-full"
			size="lg"
			theme="red"
			label="Log out"
			icon-left="lucide-log-out"
			:loading="logout.loading"
			@click="logout.submit()"
		/>
	</div>
</template>
