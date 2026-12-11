app_name = "project_management"
app_title = "Project Management"
app_publisher = "Sandeep Kumar"
app_description = "This app is to manage projects"
app_email = "sandeep.kumar@korecent.com"
app_license = "mit"

# Send non-GET requests for this app's endpoints as native `application/json`
# bodies instead of form-encoded, per-key JSON-stringified values.
use_json_request_body = True

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
add_to_apps_screen = [
    {
        "name": "project_management",
        "logo": "/assets/project_management/images/images.png",
        "title": "Project Management",
        "route": "/desk/project-management",
    }
]

# The dock, the rail down the left of the desk, is a document rather than a hook. Author it in
# Manage Dock on a developer-mode site and press Export to App, and it is written to
# `project_management/dock/project_management/project_management.json` for git to carry. An app that ships none has no
# rail: its sidebar gets a switcher in the header instead.
#
# A companion app, one that extends a host app rather than standing on its own, says so with
# `mount_on` on that same record, and its entries are appended to the host's rail. Mounting keeps
# the companion off the apps screen, so it takes precedence over any add_to_apps_screen above.

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
app_include_css = "/assets/project_management/css/dashboard.css?v=20261211-4"
app_include_js = "/assets/project_management/js/project_management.js?v=20261211-2"

fixtures = [
    {
        "dt": "Dashboard Chart",
        "filters": [
            [
                "name",
                "in",
                [
                    "Task Status Overview",
                    "Tasks by Project",
                    "Project Status Overview",
                    "Deliverable Status Overview",
                ],
            ]
        ],
    },
    {
        "dt": "Number Card",
        "filters": [
            [
                "name",
                "in",
                ["Pending Tasks", "Completed Tasks", "Total Tasks", "Total Projects"],
            ]
        ],
    },
]

# include js, css files in header of web template
# web_include_css = "/assets/project_management/css/project_management.css"
# web_include_js = "/assets/project_management/js/project_management.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "project_management/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_kanban_js = {"doctype" : "public/js/doctype_kanban.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "project_management/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Setup Wizard
# ------------

# open a fresh site's setup in this app's own UI instead of the desk wizard.
# must be a non-desk route (not under /desk or /app); to customize setup within
# desk, use setup_wizard_stages / setup_wizard_complete instead.
# setup_wizard_url = "/project_management/setup"

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "project_management.utils.jinja_methods",
# 	"filters": "project_management.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "project_management.install.before_install"
# after_install = "project_management.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "project_management.uninstall.before_uninstall"
# after_uninstall = "project_management.uninstall.after_uninstall"

# Disable / Enable
# ----------------
# Called when this app is logically disabled or re-enabled on a site,
# without uninstalling it. Use this to hide/restore fields this app adds
# to other apps' doctypes.

# before_disable = "project_management.uninstall.before_disable"
# after_disable = "project_management.uninstall.after_disable"
# before_enable = "project_management.install.before_enable"
# after_enable = "project_management.install.after_enable"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "project_management.utils.before_app_install"
# after_app_install = "project_management.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "project_management.utils.before_app_uninstall"
# after_app_uninstall = "project_management.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "project_management.build.after_build"

# To hook into the build process of other apps
# The list of apps being built is passed as an argument

# after_app_build = "project_management.build.after_app_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "project_management.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["project_management.search.awesomebar_results"]

# Permissions
# -----------
# Permissions evaluated in scripted ways

permission_query_conditions = {
    "Project": "project_management.permissions.get_project_permission_query",
    "Task": "project_management.permissions.get_task_permission_query",
    "My Day Task": "project_management.permissions.get_my_day_task_permission_query",
    "Time Log": "project_management.permissions.get_time_log_permission_query",
    "Deliverable": "project_management.permissions.get_deliverable_permission_query",
}

has_permission = {
    "Project": "project_management.permissions.has_project_permission",
    "Task": "project_management.permissions.has_task_permission",
    "My Day Task": "project_management.permissions.has_my_day_task_permission",
    "Time Log": "project_management.permissions.has_time_log_permission",
    "Deliverable": "project_management.permissions.has_deliverable_permission",
}

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"project_management.tasks.all"
# 	],
# 	"daily": [
# 		"project_management.tasks.daily"
# 	],
# 	"hourly": [
# 		"project_management.tasks.hourly"
# 	],
# 	"weekly": [
# 		"project_management.tasks.weekly"
# 	],
# 	"monthly": [
# 		"project_management.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "project_management.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "project_management.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "project_management.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "project_management.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["project_management.utils.before_request"]
# after_request = ["project_management.utils.after_request"]

# Job Events
# ----------
# before_job = ["project_management.utils.before_job"]
# after_job = ["project_management.utils.after_job"]

# after_file_upload = ["project_management.utils.after_file_upload"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"project_management.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
export_python_type_annotations = True

# Require all whitelisted methods to have type annotations
require_type_annotated_api_methods = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

scheduler_events = {
    "daily": [
        "project_management.tasks.send_task_reminders"
    ]
}

# Load the frontend on every path under /portalW
website_route_rules = [
    {"from_route": "/portal/<path:app_path>", "to_route": "portal"},
]

doc_events = {
    "Project": {
        "after_insert": "project_management.raven_integration.sync_project_raven",
        "on_update": "project_management.raven_integration.sync_project_raven",
        "on_trash": "project_management.raven_integration.delete_project_raven_workspace"
    }
}
