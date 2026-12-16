<script setup lang="ts">
import { computed, provide } from "vue";
import { useRoute } from "vue-router";
import {
	DesktopShell,
	MobileNav,
	MobileNavItem,
	MobileShell,
	ScrollArea,
	Sidebar,
	SidebarHeader,
	SidebarItem,
	SidebarLabel,
	useCall,
} from "frappe-ui";
import {
	dashboardKey,
	isPhone,
	portalMethod,
	useDarkMode,
	useLogout,
	type Dashboard,
	type Portal,
} from "../portal";

const props = defineProps<{ portal: Portal }>();

const route = useRoute();

const dashboard = useCall<Dashboard>({
	url: portalMethod(props.portal, "get_dashboard"),
});
provide(dashboardKey, dashboard);

const logout = useLogout();

const darkMode = useDarkMode();

const menuItems = computed(() => [
	{
		label: darkMode.value ? "Light mode" : "Dark mode",
		icon: darkMode.value ? "lucide-sun" : "lucide-moon",
		onClick: () => (darkMode.value = !darkMode.value),
	},
	{
		label: "Log out",
		icon: "lucide-log-out",
		onClick: () => logout.submit(),
	},
]);
</script>

<template>
	<MobileShell v-if="isPhone" class="text-ink-gray-9">
		<RouterView />
		<template #nav>
			<MobileNav>
				<MobileNavItem
					label="Dashboard"
					icon="lucide-layout-dashboard"
					:route="`/${portal}/dashboard`"
				/>
				<MobileNavItem
					label="Projects"
					icon="lucide-folder-kanban"
					:route="`/${portal}/projects`"
					:active="route.path.startsWith(`/${portal}/project`)"
				/>
				<MobileNavItem
					label="Account"
					icon="lucide-circle-user"
					:route="`/${portal}/account`"
				/>
			</MobileNav>
		</template>
	</MobileShell>
	<div v-else class="h-screen w-full bg-surface-base text-ink-gray-9">
		<DesktopShell>
			<template #sidebar>
				<Sidebar width="14rem" class="border-r" aria-label="Project portal">
					<SidebarHeader
						title="Project Portal"
						:subtitle="portal === 'client' ? 'Client portal' : 'Vendor portal'"
						:menu-items="menuItems"
					/>
					<ScrollArea class="min-h-0 flex-1" viewport-class="px-2 pt-0.5 pb-10">
						<SidebarItem
							label="Dashboard"
							icon="lucide-layout-dashboard"
							:route="`/${portal}/dashboard`"
						/>
						<SidebarLabel>Projects</SidebarLabel>
						<div class="space-y-0.5">
							<SidebarItem
								v-for="project in dashboard.data?.projects"
								:key="project.name"
								:label="project.project_name"
								icon="lucide-folder-kanban"
								:route="`/${portal}/project/${project.name}`"
								:active="route.params.projectName === project.name"
							/>
							<p
								v-if="dashboard.data && !dashboard.data.projects.length"
								class="px-2 py-1 text-sm text-ink-gray-5"
							>
								No projects yet
							</p>
						</div>
					</ScrollArea>
				</Sidebar>
			</template>
			<RouterView />
		</DesktopShell>
	</div>
</template>
