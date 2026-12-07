
import frappe
from raven.api.raven_users import give_raven_access


def get_project_members(project):
    internal_members = set()

    if project.project_manager:
        internal_members.add(project.project_manager)

    for member in project.project_team_members:
        if member.user:
            internal_members.add(member.user)

    vendor_members = set()

    for member in project.project_vendor_members:
        if member.user:
            vendor_members.add(member.user)

    client_members = set()

    for member in project.project_client_members:
        if member.user:
            client_members.add(member.user)

    channel_members = {
        "internal": internal_members,
        "external": internal_members | vendor_members,
        "discussion": internal_members | client_members
    }

    workspace_members = (
        internal_members | vendor_members | client_members
    )

    return workspace_members, channel_members




def give_raven_access_to_members(users):
    if not users:
        return
    users = list(users)
    existing_raven_users = set(
        frappe.get_all(
            "Raven User",
            filters={"user": ["in", users]},
            pluck="user"
        )
    )
    users_with_role = set(
        frappe.get_all(
            "Has Role",
            filters={
                "parent": ["in", users],
                "parenttype": "User",
                "role": "Raven User"
            },
            pluck="parent"
        )
    )
    for user in users:
        if user in existing_raven_users and user in users_with_role:
            continue
        user_doc = frappe.get_doc("User", user)
        user_doc.flags.ignore_permissions = True
        give_raven_access(user_doc)


def get_or_create_workspace(project):
    workspace_name = "Project " + project.name

    if frappe.db.exists("Raven Workspace", workspace_name):
        return workspace_name

    workspace = frappe.get_doc({
        "doctype": "Raven Workspace",
        "workspace_name": workspace_name,
        "type": "Private",
        "description": "Private workspace for Project " + project.name,
        "owner": project.project_manager
    })

    workspace.insert(ignore_permissions=True)

    return workspace.name


def sync_workspace_members(workspace, users, project_manager):
    existing_members = frappe.get_all(
        "Raven Workspace Member",
        filters={
            "workspace": workspace
        },
        fields=[
            "name",
            "user",
            "is_admin"
        ]
    )

    existing_users = {
        member.user: member
        for member in existing_members
    }

    new_users = users - set(existing_users)

    sorted_new_users = sorted(
        new_users,
        key=lambda user: user != project_manager
    )

    for user in sorted_new_users:
        frappe.get_doc({
            "doctype": "Raven Workspace Member",
            "workspace": workspace,
            "user": user,
            "is_admin": 1 if user == project_manager else 0
        }).insert(ignore_permissions=True)

    current_members = frappe.get_all(
        "Raven Workspace Member",
        filters={
            "workspace": workspace
        },
        fields=[
            "name",
            "user",
            "is_admin"
        ]
    )

    for member in current_members:
        if (
            member.user == project_manager
            and not member.is_admin
        ):
            member_doc = frappe.get_doc(
                "Raven Workspace Member",
                member.name
            )

            member_doc.is_admin = 1
            member_doc.save(ignore_permissions=True)

    for member in current_members:
        if (
            member.user != project_manager
            and member.is_admin
        ):
            member_doc = frappe.get_doc(
                "Raven Workspace Member",
                member.name
            )

            member_doc.is_admin = 0
            member_doc.save(ignore_permissions=True)

    existing_users = {
        member.user: member
        for member in current_members
    }

    removed_users = set(existing_users) - users

    for user in removed_users:
        member_doc = frappe.get_doc(
            "Raven Workspace Member",
            existing_users[user].name
        )

        member_doc.delete(ignore_permissions=True)


def get_or_create_channel(workspace, channel_name):
    channel = frappe.db.get_value(
        "Raven Channel",
        {
            "workspace": workspace,
            "channel_name": channel_name
        },
        "name"
    )

    if channel:
        return channel

    channel_doc = frappe.get_doc({
        "doctype": "Raven Channel",
        "channel_name": channel_name,
        "type": "Private",
        "workspace": workspace
    })

    channel_doc.flags.do_not_add_member = True
    channel_doc.flags.ignore_channel_member_check = True

    channel_doc.insert(ignore_permissions=True)

    return channel_doc.name


def sync_channel_members(channel, users, project_manager):
    existing_members = frappe.get_all(
        "Raven Channel Member",
        filters={
            "channel_id": channel
        },
        fields=[
            "name",
            "user_id",
            "is_admin"
        ]
    )

    existing_users = {
        member.user_id: member
        for member in existing_members
    }

    new_users = users - set(existing_users)

    sorted_new_users = sorted(
        new_users,
        key=lambda user: user != project_manager
    )

    for user in sorted_new_users:
        frappe.get_doc({
            "doctype": "Raven Channel Member",
            "channel_id": channel,
            "user_id": user,
            "is_admin": 1 if user == project_manager else 0
        }).insert(ignore_permissions=True)

    current_members = frappe.get_all(
        "Raven Channel Member",
        filters={
            "channel_id": channel
        },
        fields=[
            "name",
            "user_id",
            "is_admin"
        ]
    )

    for member in current_members:
        if (
            member.user_id == project_manager
            and not member.is_admin
        ):
            member_doc = frappe.get_doc(
                "Raven Channel Member",
                member.name
            )

            member_doc.is_admin = 1
            member_doc.save(ignore_permissions=True)

    for member in current_members:
        if (
            member.user_id != project_manager
            and member.is_admin
        ):
            member_doc = frappe.get_doc(
                "Raven Channel Member",
                member.name
            )

            member_doc.is_admin = 0
            member_doc.save(ignore_permissions=True)

    existing_users = {
        member.user_id: member
        for member in current_members
    }

    removed_users = set(existing_users) - users

    for user in removed_users:
        member_doc = frappe.get_doc(
            "Raven Channel Member",
            existing_users[user].name
        )

        member_doc.delete(ignore_permissions=True)


def sync_project_raven(doc, method=None):
    if not doc.project_manager:
        return

    workspace_members, channel_members = get_project_members(doc)

    give_raven_access_to_members(workspace_members)

    workspace = get_or_create_workspace(doc)

    frappe.db.set_value(
        "Raven Workspace",
        workspace,
        "owner",
        doc.project_manager
    )

    sync_workspace_members(
        workspace,
        workspace_members,
        doc.project_manager
    )

    for channel_name, users in channel_members.items():
        channel = get_or_create_channel(
            workspace,
            channel_name
        )

        sync_channel_members(
            channel,
            users,
            doc.project_manager
        )


def delete_project_raven_workspace(doc, method=None):
    workspace_name = "Project " + doc.name

    if frappe.db.exists("Raven Workspace", workspace_name):
        frappe.delete_doc(
            "Raven Workspace",
            workspace_name,
            ignore_permissions=True
        )
