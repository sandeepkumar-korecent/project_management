<script setup lang="ts">
import { useRouter } from "vue-router";
import { Button, ErrorMessage, LoadingText, useCall } from "frappe-ui";
import EmptyState from "../components/EmptyState.vue";
import { redirectToLogin, useLogout } from "../portal";

const router = useRouter();

const session = useCall<{ logged_in: boolean; role: "client" | "vendor" | "unauthorized" | null }>(
	{
		url: "/api/v2/method/project_management.api.portal.get_portal_session",
		onSuccess(data) {
			if (!data.logged_in) {
				redirectToLogin();
			} else if (data.role === "client" || data.role === "vendor") {
				router.replace(`/${data.role}/dashboard`);
			}
		},
	}
);

const logout = useLogout();
</script>

<template>
	<div class="flex min-h-screen items-center justify-center bg-surface-base px-4">
		<ErrorMessage v-if="session.error" :message="session.error.message" />
		<EmptyState
			v-else-if="session.data?.role === 'unauthorized'"
			icon="lucide-shield-x"
			title="No portal access"
			description="Your account is not a client or vendor on any project."
		>
			<Button
				class="mt-2"
				label="Log in as another user"
				:loading="logout.loading"
				@click="logout.submit()"
			/>
		</EmptyState>
		<LoadingText v-else text="Checking your login…" />
	</div>
</template>
