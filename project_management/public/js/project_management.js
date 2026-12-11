(function () {
	let dashboardPanels = null;
	let dashboardReadyTimer = null;
	const statusColors = new Map([
		["open", "--surface-amber-7"],
		["pending", "--surface-amber-7"],
		["draft", "--surface-amber-7"],
		["planning", "--surface-amber-7"],
		["in progress", "--surface-blue-7"],
		["working", "--surface-blue-7"],
		["completed", "--surface-green-7"],
		["done", "--surface-green-7"],
		["closed", "--surface-green-7"],
		["submitted", "--surface-violet-7"],
		["under review", "--surface-violet-7"],
		["accepted", "--surface-teal-7"],
		["approved", "--surface-teal-7"],
		["overdue", "--surface-red-7"],
		["rejected", "--surface-red-7"],
		["cancelled", "--surface-red-7"],
		["blocked", "--surface-red-7"],
		["on hold", "--surface-red-7"],
		["changes requested", "--surface-red-7"],
	]);
	const statusChartBlocks = new Set([
		"pm-task-status",
		"pm-project-status",
		"pm-deliverable-status",
	]);

	function getColorToken(token) {
		return getComputedStyle(document.documentElement).getPropertyValue(token).trim();
	}

	function installStatusChartColors() {
		const makeChart = frappe.utils?.make_chart;
		if (!makeChart || makeChart.projectManagementStatusColors) return;

		const wrappedMakeChart = function (element, options, ...args) {
			const block = element?.closest?.(".ce-block[data-id]");
			if (
				block &&
				statusChartBlocks.has(block.dataset.id) &&
				["pie", "donut"].includes(options?.type) &&
				Array.isArray(options?.data?.labels)
			) {
				options = {
					...options,
					colors: options.data.labels.map(
						(label) =>
							getColorToken(
								statusColors.get(String(label).trim().toLowerCase()) ||
									"--surface-gray-6"
							)
					),
				};
			}

			return makeChart.call(this, element, options, ...args);
		};
		wrappedMakeChart.projectManagementStatusColors = true;
		frappe.utils.make_chart = wrappedMakeChart;
	}

	function isProjectManagementWorkspace() {
		const route = frappe.get_route() || [];
		const routeText = route.join("/").toLowerCase().replace(/[^a-z0-9/]/g, "");
		const path = window.location.pathname.toLowerCase();
		return (
			routeText.includes("workspaces/projectmanagement") ||
			routeText === "projectmanagement" ||
			path.includes("/desk/project-management")
		);
	}

	function escapeHtml(value) {
		const element = document.createElement("div");
		element.textContent = value == null ? "" : String(value);
		return element.innerHTML;
	}

	function formatDate(date) {
		return new Intl.DateTimeFormat(undefined, {
			weekday: "long",
			day: "numeric",
			month: "long",
		}).format(date);
	}

	function getGreeting() {
		const hour = new Date().getHours();
		if (hour < 12) return "Good morning";
		if (hour < 18) return "Good afternoon";
		return "Good evening";
	}

	function renderGreeting() {
		const title = document.querySelector(
			"body.project-management-workspace .ce-header"
		);
		const subtitle = document.querySelector(
			"body.project-management-workspace .ce-paragraph"
		);

		if (title) {
			const fullName = frappe.boot.user.full_name || "Administrator";
			title.textContent = `${getGreeting()}, ${fullName}`;
		}

		if (subtitle) {
			subtitle.remove();
		}
	}

	function renderActivityPanels() {
		const container = document.querySelector(
			"body.project-management-workspace .editor-js-container"
		);
		if (!container) return;

		if (dashboardPanels) dashboardPanels.remove();

		dashboardPanels = document.createElement("div");
		dashboardPanels.className = "pm-dashboard-panels";
		dashboardPanels.innerHTML = `
			<section class="pm-dashboard-panel">
				<div class="pm-dashboard-panel-head">
					<h3>Recent Projects</h3>
					<a href="/desk/project-management/project">View all</a>
				</div>
				<div class="pm-project-list"><div class="pm-dashboard-loading">Loading projects…</div></div>
			</section>
			<section class="pm-dashboard-panel">
				<div class="pm-dashboard-panel-head">
					<h3>Recent Deliverables</h3>
					<a href="/desk/project-management/deliverable">View all</a>
				</div>
				<div class="pm-deliverable-list"><div class="pm-dashboard-loading">Loading deliverables…</div></div>
			</section>
		`;
		container.after(dashboardPanels);

		loadProjects();
		loadDeliverables();
	}

	async function loadProjects() {
		const target = dashboardPanels?.querySelector(".pm-project-list");
		if (!target) return;

		try {
			const response = await frappe.call({
				method: "frappe.client.get_list",
				args: {
					doctype: "Project",
					fields: ["name", "project_name", "status", "modified"],
					order_by: "modified desc",
					limit_page_length: 5,
				},
			});
			const projects = response.message || [];

			if (!projects.length) {
				target.innerHTML = '<div class="pm-dashboard-empty">No recent projects</div>';
				return;
			}

			target.innerHTML = projects
				.map(
					(project) => `
						<a class="pm-dashboard-row" href="/desk/project-management/project/${encodeURIComponent(project.name)}">
							<div>
								<strong>${escapeHtml(project.project_name || project.name)}</strong>
								<span>${escapeHtml(project.name)}</span>
							</div>
							<span class="es-badge pm-status pm-status-${String(project.status || "planning").toLowerCase().replace(/[^a-z]+/g, "-")}">
								${escapeHtml(project.status || "Planning")}
							</span>
						</a>
					`
				)
				.join("");
		} catch (error) {
			target.innerHTML = '<div class="pm-dashboard-empty">Unable to load projects</div>';
		}
	}

	async function loadDeliverables() {
		const target = dashboardPanels?.querySelector(".pm-deliverable-list");
		if (!target) return;

		try {
			const response = await frappe.call({
				method: "frappe.client.get_list",
				args: {
					doctype: "Deliverable",
					fields: ["name", "deliverable_name", "status", "project", "submitted_on"],
					order_by: "modified desc",
					limit_page_length: 5,
				},
			});
			const deliverables = response.message || [];

			if (!deliverables.length) {
				target.innerHTML = '<div class="pm-dashboard-empty">No recent deliverables</div>';
				return;
			}

			target.innerHTML = deliverables
				.map(
					(deliverable) => `
						<a class="pm-dashboard-row" href="/desk/project-management/deliverable/${encodeURIComponent(deliverable.name)}">
							<div>
								<strong>${escapeHtml(deliverable.deliverable_name || deliverable.name)}</strong>
								<span>${escapeHtml(deliverable.project || deliverable.name)}</span>
							</div>
							<span class="es-badge pm-status pm-status-${String(deliverable.status || "submitted").toLowerCase().replace(/[^a-z]+/g, "-")}">
								${escapeHtml(deliverable.status || "Submitted")}
							</span>
						</a>
					`
				)
				.join("");
		} catch (error) {
			target.innerHTML = '<div class="pm-dashboard-empty">Unable to load deliverables</div>';
		}
	}

	function setProjectManagementWorkspaceClass() {
		installStatusChartColors();
		const active = isProjectManagementWorkspace();
		document.body.classList.toggle("project-management-workspace", active);

		if (!active) {
			if (dashboardReadyTimer) clearInterval(dashboardReadyTimer);
			dashboardReadyTimer = null;
			dashboardPanels?.remove();
			dashboardPanels = null;
			return;
		}

		if (dashboardReadyTimer) clearInterval(dashboardReadyTimer);
		dashboardReadyTimer = setInterval(() => {
			installStatusChartColors();
			const container = document.querySelector(
				"body.project-management-workspace .editor-js-container"
			);
			if (!container) return;

			renderGreeting();
			if (!dashboardPanels || !dashboardPanels.isConnected) {
				renderActivityPanels();
			}
		}, 500);

		requestAnimationFrame(() => {
			const container = document.querySelector(
				"body.project-management-workspace .editor-js-container"
			);
			if (container) {
				renderGreeting();
				renderActivityPanels();
			}
		});
	}

	frappe.router.on("change", setProjectManagementWorkspaceClass);
	setProjectManagementWorkspaceClass();
})();
