<script setup lang="ts">
import { computed, provide } from "vue";
import { useRoute } from "vue-router";
import { Button, ErrorMessage, LoadingText, TabList, Tabs, TabTrigger, useCall } from "frappe-ui";
import PortalHeader from "../components/PortalHeader.vue";
import { portalMethod, projectKey, type Portal, type ProjectDetails } from "../portal";

const props = defineProps<{ portal: Portal }>();

const route = useRoute();
const projectName = computed(() => String(route.params.projectName));

const details = useCall<ProjectDetails, { project_name: string }>({
	url: portalMethod(props.portal, "get_project_details"),
	params: () => ({ project_name: projectName.value }),
	refetch: true,
});
provide(projectKey, details);

const tabs = computed(() => {
	const prefix = props.portal === "client" ? "ClientProject" : "VendorProject";
	const sections =
		props.portal === "client"
			? [
					{ value: "overview", label: "Overview", name: `${prefix}Overview` },
					{ value: "members", label: "Members", name: `${prefix}Members` },
					{ value: "tasks", label: "Tasks", name: `${prefix}Tasks` },
					{
						value: "deliverables",
						label: "Deliverables",
						name: `${prefix}Deliverables`,
					},
			  ]
			: [
					{ value: "overview", label: "Overview", name: `${prefix}Overview` },
					{ value: "tasks", label: "Tasks", name: `${prefix}Tasks` },
					{
						value: "deliverables",
						label: "Deliverables",
						name: "VendorSubmittedDeliverables",
					},
			  ];
	return sections.map((section) => ({
		...section,
		route: { name: section.name, params: { projectName: projectName.value } },
	}));
});

const discussionUrl = computed(() => {
	const workspace = encodeURIComponent(`Project ${projectName.value}`);
	const channelType = props.portal === "client" ? "discussion" : "external";
	const channel = `project-${projectName.value.toLowerCase()}-${channelType}`;
	return `/raven/${workspace}/${channel}`;
});

function openDiscussion() {
	window.location.assign(discussionUrl.value);
}
</script>

<template>
	<PortalHeader
		:crumbs="[
			{ label: 'Dashboard', route: `/${portal}/dashboard` },
			{
				label: details.data?.project.project_name ?? projectName,
				route: `/${portal}/project/${projectName}`,
			},
		]"
		:back-route="`/${portal}/projects`"
	>
		<template #actions="{ compact }">
			<Button
				label="Discussion"
				:icon="compact ? 'lucide-messages-square' : undefined"
				:icon-left="compact ? undefined : 'lucide-messages-square'"
				:variant="compact ? 'ghost' : 'subtle'"
				@click="openDiscussion"
			/>
		</template>
	</PortalHeader>

	<div class="mx-auto max-w-4xl px-3 pb-10 pt-4 sm:px-5">
		<Tabs>
			<TabList>
				<TabTrigger
					v-for="tab in tabs"
					:key="tab.value"
					:value="tab.value"
					:label="tab.label"
					:route="tab.route"
				/>
			</TabList>
		</Tabs>

		<div class="pt-6">
			<ErrorMessage v-if="details.error" :message="details.error.message" />
			<LoadingText v-else-if="!details.data" />
			<div v-else class="content-enter"><RouterView /></div>
		</div>
	</div>
</template>
