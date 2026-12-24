(() => {
	const STATUS_COLORS = {
		Completed: "#84d4a1",
		Accepted: "#84d4a1",
		"In Progress": "#84c5f9",
		Open: "#bb9df1",
		Planning: "#bb9df1",
		Submitted: "#bb9df1",
		"On Hold": "#f5ca8e",
		"Changes Requested": "#f5ca8e",
		Blocked: "#fca0a4",
	};
	const CHARTS = [
		"Task Status Overview",
		"Project Status Overview",
		"Deliverable Status Overview",
	];

	const ChartWidget = frappe.widget.widget_factory.chart;
	const get_chart_args = ChartWidget.prototype.get_chart_args;

	ChartWidget.prototype.get_chart_args = function () {
		const args = get_chart_args.call(this);
		if (CHARTS.includes(this.chart_doc.name)) {
			args.colors = args.data.labels.map((label) => STATUS_COLORS[label] || "#c7c7c7");
		}
		return args;
	};
})();
