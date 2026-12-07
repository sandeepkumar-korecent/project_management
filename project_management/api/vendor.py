
import frappe
from frappe import _
from project_management.utils import is_project_vendor_member
from project_management.api.portal import (
    get_current_portal_user
)


def get_vendor_projects(user):
    memberships = frappe.get_all(
        "Project Vendor Member",
        filters={
            "user": user,
            "parenttype": "Project",
            "parentfield": "project_vendor_members"
        },
        fields=["parent"],
        page_length=10000
    )

    project_names = list(set([
        member.parent for member in memberships
    ]))

    if not project_names:
        return []

    projects = frappe.get_all(
        "Project",
        filters={
            "name": ["in", project_names]
        },
        fields=[
            "name",
            "project_name",
            "client",
            "status",
            "start_date",
            "end_date",
            "description"
        ],
        order_by="creation desc",
        page_length=1000
    )

    return projects


@frappe.whitelist()
def get_dashboard():
    user = get_current_portal_user("Project Vendor")

    projects = get_vendor_projects(user)

    project_names = [
        project.name for project in projects
    ]

    if not project_names:
        return {
            "summary": {
                "total_projects": 0,
                "total_tasks": 0,
                "completed_tasks": 0,
                "total_deliverables": 0
            },
            "projects": [],
            "tasks": [],
            "deliverables": []
        }

    task_filters = {
        "project": ["in", project_names],
        "assigned_to": user
    }

    total_tasks = frappe.db.count(
        "Task",
        filters=task_filters
    )

    completed_tasks = frappe.db.count(
        "Task",
        filters={
            "project": ["in", project_names],
            "assigned_to": user,
            "status": "Completed"
        }
    )

    deliverable_filters = {
        "project": ["in", project_names],
        "submitted_by": user
    }

    total_deliverables = frappe.db.count(
        "Deliverable",
        filters=deliverable_filters
    )

    tasks = frappe.get_all(
        "Task",
        filters=task_filters,
        fields=[
            "name",
            "task_title",
            "project",
            "status",
            "start_date",
            "due_date",
            "progress"
        ],
        order_by="modified desc",
        page_length=10
    )

    deliverables = frappe.get_all(
        "Deliverable",
        filters=deliverable_filters,
        fields=[
            "name",
            "project",
            "deliverable_name",
            "status",
            "submitted_on",
            "file",
            "client_feedback"
        ],
        order_by="modified desc",
        page_length=10
    )

    return {
        "summary": {
            "total_projects": len(projects),
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "total_deliverables": total_deliverables
        },
        "projects": projects,
        "tasks": tasks,
        "deliverables": deliverables
    }


@frappe.whitelist()
def get_project_details(project_name: str):
    user = get_current_portal_user("Project Vendor")

    projects = get_vendor_projects(user)

    allowed_project_names = [
        project.name for project in projects
    ]

    if project_name not in allowed_project_names:
        frappe.throw(
            _("You do not have access to this project."),
            frappe.PermissionError
        )

    project = frappe.get_doc("Project", project_name)

    tasks = frappe.get_all(
        "Task",
        filters={
            "project": project_name,
            "assigned_to": user
        },
        fields=[
            "name",
            "task_title",
            "description",
            "assigned_to",
            "status",
            "start_date",
            "due_date",
            "progress"
        ],
        order_by="creation asc"
    )

    task_names = [
        task.name for task in tasks
    ]

    submitted_task_names = set()

    if task_names:
        linked_tasks = frappe.get_all(
            "Deliverable Task",
            filters={
                "task": ["in", task_names],
                "parenttype": "Deliverable",
                "parentfield": "tasks"
            },
            fields=["task"],
            page_length=10000
        )

        submitted_task_names = {
            item.task for item in linked_tasks
        }

    for task in tasks:
        task["is_submitted"] = task.name in submitted_task_names

    deliverables = frappe.get_all(
        "Deliverable",
        filters={
            "project": project_name,
            "submitted_by": user
        },
        fields=[
            "name",
            "deliverable_name",
            "description",
            "status",
            "submitted_on",
            "file",
            "client_feedback",
            "reviewed_by",
            "reviewed_on"
        ],
        order_by="creation desc"
    )

    return {
        "project": {
            "name": project.name,
            "project_name": project.project_name,
            "client": project.client,
            "status": project.status,
            "start_date": project.start_date,
            "end_date": project.end_date,
            "description": project.description
        },
        "tasks": tasks,
        "deliverables": deliverables
    }


@frappe.whitelist(methods=["POST"])
def submit_deliverable(
    project_name: str,
    deliverable_name: str,
    description: str,
    file_url: str,
    task_names: str
):
    user = get_current_portal_user("Project Vendor")

    projects = get_vendor_projects(user)

    allowed_project_names = [
        project.name for project in projects
    ]

    if project_name not in allowed_project_names:
        frappe.throw(
            _("You do not have access to this project."),
            frappe.PermissionError
        )

    if not deliverable_name or not deliverable_name.strip():
        frappe.throw(_("Please enter a deliverable name."))

    if not file_url:
        frappe.throw(_("Please upload a file."))

    task_names = frappe.parse_json(task_names) or []

    if not isinstance(task_names, list) or not task_names:
        frappe.throw(_("Please select at least one completed task."))

    if len(task_names) != len(set(task_names)):
        frappe.throw(_("Duplicate tasks are not allowed."))

    already_submitted = frappe.get_all(
        "Deliverable Task",
        filters={
            "task": ["in", task_names],
            "parenttype": "Deliverable",
            "parentfield": "tasks"
        },
        fields=["task"],
        page_length=10000
    )

    if already_submitted:
        frappe.throw(
            _("Some selected tasks have already been submitted.")
        )

    selected_tasks = frappe.get_all(
        "Task",
        filters={
            "name": ["in", task_names],
            "project": project_name,
            "assigned_to": user,
            "status": "Completed"
        },
        fields=["name"]
    )

    if len(selected_tasks) != len(task_names):
        frappe.throw(
            _("You can submit only completed tasks assigned to you in this project."),
            frappe.PermissionError
        )

    file_name = frappe.db.get_value(
        "File",
        {
            "file_url": file_url,
            "owner": user
        },
        "name"
    )

    if not file_name:
        frappe.throw(
            _("Uploaded file not found or access denied.")
        )

    deliverable = frappe.get_doc({
        "doctype": "Deliverable",
        "project": project_name,
        "deliverable_name": deliverable_name.strip(),
        "description": description or "",
        "file": file_url,
        "submitted_by": user,
        "submitted_on": frappe.utils.now_datetime(),
        "status": "Submitted"
    })

    for task_name in task_names:
        deliverable.append("tasks", {
            "task": task_name
        })

    deliverable.insert(ignore_permissions=True)

    frappe.db.set_value(
        "File",
        file_name,
        {
            "attached_to_doctype": "Deliverable",
            "attached_to_name": deliverable.name,
            "attached_to_field": "file"
        }
    )

    return {
        "success": True,
        "message": _("Deliverable submitted successfully."),
        "deliverable": deliverable.name
    }


@frappe.whitelist(methods=["POST"])
def update_task_status(task_name: str, status: str):
    user = get_current_portal_user("Project Vendor")

    allowed_statuses = [
        "In Progress",
        "Blocked",
        "Completed"
    ]

    if status not in allowed_statuses:
        frappe.throw(_("You cannot set this task status."))

    task = frappe.db.get_value(
        "Task",
        task_name,
        ["project", "assigned_to"],
        as_dict=True
    )

    if not task:
        frappe.throw(_("Task not found."))

    if task.assigned_to != user:
        frappe.throw(
            _("You can update only your assigned tasks."),
            frappe.PermissionError
        )

    if not is_project_vendor_member(task.project, user):
        frappe.throw(
            _("You are not a vendor member of this project."),
            frappe.PermissionError
        )

    task_deliverable = frappe.db.exists(
        "Deliverable Task",
        {
            "task": task_name,
            "parenttype": "Deliverable",
            "parentfield": "tasks"
        }
    )

    if task_deliverable:
        frappe.throw(
            _("This task has already been submitted and its status cannot be changed.")
        )

    updates = {
        "status": status
    }

    if status == "Completed":
        updates["progress"] = 100
        updates["completed_on"] = frappe.utils.now_datetime()
    else:
        updates["completed_on"] = None

    frappe.db.set_value(
        "Task",
        task_name,
        updates
    )

    return {
        "success": True,
        "message": _("Task status updated successfully.")
    }


@frappe.whitelist(methods=["POST"])
def resubmit_deliverable(
    project_name: str,
    deliverable_name: str,
    file_url: str
):
    user = get_current_portal_user("Project Vendor")

    if not is_project_vendor_member(project_name, user):
        frappe.throw(_("You do not have access to this project."))

    if not frappe.db.exists("Deliverable", deliverable_name):
        frappe.throw(_("Deliverable not found."))

    deliverable = frappe.get_doc("Deliverable", deliverable_name)

    if deliverable.project != project_name:
        frappe.throw(_("This deliverable does not belong to this project."))

    if deliverable.submitted_by != user:
        frappe.throw(_("You can only resubmit your own deliverables."))

    if deliverable.status != "Changes Requested":
        frappe.throw(_("Only deliverables with requested changes can be resubmitted."))

    if not file_url:
        frappe.throw(_("Please upload a replacement file."))

    new_file = frappe.db.get_value(
        "File",
        {
            "file_url": file_url,
            "owner": user
        },
        "name"
    )

    if not new_file:
        frappe.throw(_("Please upload a valid file."))

    old_file = frappe.db.get_value(
        "File",
        {"file_url": deliverable.file},
        "name"
    )

    frappe.db.set_value(
        "Deliverable",
        deliverable.name,
        {
            "file": file_url,
            "status": "Submitted",
            "submitted_on": frappe.utils.now_datetime(),
            "client_feedback": "",
            "reviewed_by": None,
            "reviewed_on": None
        }
    )

    if old_file and old_file != new_file:
        frappe.db.set_value(
            "File",
            old_file,
            {
                "attached_to_doctype": "",
                "attached_to_name": "",
                "attached_to_field": ""
            }
        )

    frappe.db.set_value(
        "File",
        new_file,
        {
            "attached_to_doctype": "Deliverable",
            "attached_to_name": deliverable.name,
            "attached_to_field": "file"
        }
    )

    return {
        "success": True,
        "message": _("Deliverable resubmitted successfully.")
    }
