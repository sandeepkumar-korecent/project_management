# Project Management

A project management app I built on Frappe Framework with a Vue 3 portal for clients and vendors.

Project managers set up projects, tasks and team members, then keep an eye on progress, time logs and deliverables. Clients follow their projects, comment on tasks and review the work. Vendors see only the tasks assigned to them and submit deliverables. Raven keeps internal, client and vendor conversations in separate channels.

## Demo Video

A quick walkthrough of the full flow: client portal, vendor portal, deliverable review and project discussions.

https://drive.google.com/file/d/15ydyFgWSfoWif182BYJ_apB-RVSAdZDv/view?usp=drive_link

## Screenshots

The portals work in light and dark mode.

### Client side

**Client Dashboard** – project and task totals with task completion and tasks-by-project charts.

![Client Dashboard](images/client-dashboard.png)

**Client Dashboard lists** – projects, recent tasks and recent deliverables.

![Client Dashboard lists](images/client-dashboard-lists.png)

**Client Project Overview** – project ID, status, dates and description.

![Client Project Overview](images/client-overview.png)

**Client Members** – the client members on a project, with an option to invite more.

![Client Members](images/client-members.png)

**Tasks & Comments** – task status, due dates and progress. Select a task to view or add comments.

![Tasks & Comments](images/client-tasks.png)

**Deliverables & Review** – submitted work, with options to view or review each one.

![Deliverables & Review](images/client-deliverables.png)

### Vendor side

**Vendor Dashboard** – assigned projects, tasks and submitted deliverables.

![Vendor Dashboard](images/vendor-dashboard.png)

**Vendor Dashboard in dark mode** – the same page with the dark theme.

![Vendor Dashboard in dark mode](images/vendor-dashboard-dark.png)

**Vendor Project Overview** – client, dates and description of an assigned project.

![Vendor Project Overview](images/vendor-overview.png)

**Project Tasks** – only the tasks assigned to the logged-in vendor.

![Project Tasks](images/vendor-tasks.png)

**Submitted Deliverables** – deliverable history with review status and files.

![Submitted Deliverables](images/vendor-deliverables.png)

### Project discussions

**Raven channel** – each project gets its own private workspace; this is the vendor-facing `external` channel.

![Raven channel](images/Screenshot_from_2026-12-07_14-30-01.png)

### Internal team side

**Desk Workspace** – number cards, task, project and deliverable charts two per row, and recent activity.

![Desk Workspace](images/desk-dashboard.png)

## What it does

- Create projects with a Project Manager, internal team, client members and vendor members
- Track project dates, status and description
- Configure task reminders
- Create tasks under a project and assign them to a Frappe User
- Track task status (Open, In Progress, Blocked, Completed), progress, due date and completion date
- Use list, calendar and Gantt views for tasks
- Restrict task updates to the assigned user
- Let users plan their day with a personal My Day task list
- Log time against tasks with start time, end time and calculated time spent
- Let vendors submit deliverables against their completed tasks
- Let clients accept a deliverable or request changes (feedback is required for changes)
- Track delivery status as Submitted, Changes Requested or Accepted
- Let clients view tasks and add comments on them
- Create a private Raven workspace per project with separate internal, client and vendor channels
- Keep Raven membership in sync when project members change
- Show managers charts, number cards and reports for projects, tasks, deliverables and time

## DocTypes

The backend uses the standard Frappe `User` document, so no separate custom user is created. The main DocTypes are:

### 1. Client
The client account. Client users are linked to it and see only its projects.

### 2. Vendor
The vendor account. Vendor users are linked to it and see only its projects.

### 3. Project
The main project record.

- Name and description
- Client and vendor
- Project Manager and team members
- Client and vendor members
- Start and end date
- Status
- Task reminder settings

### 4. Task
A piece of work under a project.

- Linked project
- Assigned user
- Start date, due date and completion date
- Status and progress

### 5. My Day Task
A personal list of assigned tasks for a working day, with a plan date and display order.

### 6. Time Log
Time spent on a task.

- Task, project and user
- Start and end time
- Description
- Calculated time spent

### 7. Deliverable
Work submitted by a vendor.

- Linked project and related tasks (same project only)
- Description and uploaded file
- Submitted by, and submission time
- Status: Submitted, Changes Requested or Accepted
- Review comments and client feedback

## Frontend Pages

The client and vendor portals are a Vue 3 app served at `/portal`. Internal users work in Frappe Desk.

The portal is built with Frappe UI:

- **Themes:** System, Light or Dark, chosen from the Account page on phones.
- **Phones:** bottom navigation, larger buttons and inputs that don't zoom on iOS.
- **Motion:** light press and fade effects that respect the reduced-motion setting.

### Client pages

| Page | What it's for |
|---|---|
| Dashboard | Project and task totals, plus the list of projects |
| Overview | Project details |
| Discussion | Join the client project channel |
| Client Members | See who is on the project |
| Tasks & Comments | Track task progress and add comments |
| Deliverables & Review | Review submitted work, accept or request changes |

### Vendor pages

| Page | What it's for |
|---|---|
| Dashboard | Assigned projects, tasks and recent deliverables |
| Overview | Project details |
| Discussion | Join the vendor project channel |
| Project Tasks | See and update your assigned tasks |
| Submit Deliverable | Upload completed work against tasks |
| Submitted Deliverables | See review status and client feedback |

### Desk workspace

| Item | What it's for |
|---|---|
| Client, Vendor, Project, Task, My Day Task, Time Log, Deliverable | Standard list views |
| Time Tracking Report | Time spent by task, project and user |
| Project Progress Report | Progress across projects |
| Project Management Report | Combined project summary |
| Charts | Task Status, Project-Wise Tasks, plus Projects, Tasks and Deliverables by Status |
| Stat cards | Total Projects, Total Tasks, Completed Tasks and Pending Tasks using Frappe's native Number Card widget |

## User Roles

| Role | Access |
|---|---|
| System Manager | Full administrative access |
| Project Manager | Manage projects, team members, tasks, deliverables, reports and discussions |
| Project Team Member | Work on assigned tasks and use project discussions |
| Project Client | View permitted client projects and use the client portal |
| Project Vendor | View permitted vendor projects and use the vendor portal |

## How access works

Client and vendor users sign in to the portal with their Frappe account and see only what belongs to them.

- Client API methods return only projects and records for the logged-in client
- Vendor API methods return only projects and records for the logged-in vendor
- Vendors can see only tasks assigned to their own user
- Vendors can see only deliverables they submitted
- Portal APIs use the current Frappe session and never accept a user ID from the browser
- Document and task permissions are checked on the server

## Project discussions

The app creates a private Raven workspace for each project, with three channels:

| Channel | Members | Purpose |
|---|---|---|
| `internal` | Project Manager and Team Members | Internal discussion |
| `discussion` | Project Manager, Team Members and Client Members | Client-facing discussion |
| `external` | Project Manager, Team Members and Vendor Members | Vendor-facing discussion |

Clients never get the vendor channel, and vendors never get the client channel. Managers and team members can use all three from Desk and Raven.

## Project flow

1. The manager creates a project in Frappe Desk.
2. Team, client and vendor members are added, and the Raven workspace is created.
3. Tasks are created and assigned.
4. Team members and vendors work on their tasks and update progress.
5. Clients follow progress and comment on tasks.
6. The vendor completes tasks and submits a deliverable with a file.
7. The client reviews it and accepts it or requests changes with feedback.
8. The manager follows everything through the dashboard and reports.

## Tech stack

Frappe Framework, Python, MariaDB, Redis, Vue 3, TypeScript, Vue Router, Tailwind CSS, Vite and Raven.

## Setup

You'll need Frappe Bench, Node.js and npm, MariaDB, Redis, Git, and Raven if you want project discussions.

From the bench directory:

```bash
bench get-app <repository-url>
bench --site <site-name> install-app project_management
bench --site <site-name> migrate
bench --site <site-name> clear-cache
```

Install Raven if you don't have it (use a branch compatible with your Frappe version):

```bash
bench get-app --branch develop https://github.com/frappe/raven
bench --site <site-name> install-app raven
```

Build the portal:

```bash
cd apps/project_management
npm install
npm run build
cd ../..
bench build --app project_management
bench start
```

During development you can run `npm run dev` from `apps/project_management` instead of building.

## Security notes

- Permissions are enforced on the server, not by hiding things in the frontend
- Client and vendor data is isolated by account membership
- Task assignment and deliverable ownership are checked on the server
- Don't commit passwords, API keys, CSRF tokens or session cookies
- Check screenshots for sensitive data before sharing them

## License

MIT License

## Author

Sandeep Kumar
