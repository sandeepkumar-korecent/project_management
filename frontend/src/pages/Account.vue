<script setup lang="ts">
import { Button, Switch } from "frappe-ui";
import PortalHeader from "../components/PortalHeader.vue";
import { useDarkMode, useLogout, type Portal } from "../portal";

defineProps<{ portal: Portal }>();

const darkMode = useDarkMode();
const logout = useLogout();
const user = window.user;
</script>

<template>
	<PortalHeader :crumbs="[{ label: 'Account', route: `/${portal}/account` }]" />

	<div class="mx-auto max-w-4xl space-y-6 px-3 pb-10 pt-4 sm:px-5">
		<p v-if="user" class="text-sm text-ink-gray-5">Signed in as {{ user }}</p>
		<Switch v-model="darkMode" label="Dark mode" icon="lucide-moon" />
		<Button
			class="w-full"
			theme="red"
			label="Log out"
			icon-left="lucide-log-out"
			:loading="logout.loading"
			@click="logout.submit()"
		/>
	</div>
</template>
