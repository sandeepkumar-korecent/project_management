import { computed, inject, ref, type InjectionKey } from "vue";
import { dayjs, useCall, useColorScheme } from "frappe-ui";

export type Portal = "client" | "vendor";

export interface Project {
  name: string;
  project_name: string;
  client?: string;
  status: string;
  start_date?: string;
  end_date?: string;
  description?: string;
}

export interface Task {
  name: string;
  task_title: string;
  project?: string;
  status: string;
  start_date?: string;
  due_date?: string;
  progress?: number;
  is_submitted?: boolean;
}

export interface Deliverable {
  name: string;
  deliverable_name: string;
  project?: string;
  description?: string;
  status: string;
  submitted_on?: string;
  file?: string;
  client_feedback?: string;
  tasks?: { name: string; task_title: string }[];
}

export interface Member {
  user: string;
  full_name?: string;
  client?: string;
}

export interface Dashboard {
  projects: Project[];
  tasks: Task[];
  deliverables: Deliverable[];
  total_projects?: number;
  total_tasks?: number;
  completed_tasks?: number;
  pending_tasks?: number;
  summary?: {
    total_projects: number;
    total_tasks: number;
    completed_tasks: number;
    total_deliverables: number;
  };
}

export interface ProjectDetails {
  project: Project;
  tasks: Task[];
  deliverables: Deliverable[];
  members?: Member[];
}

export interface Resource<T> {
  data: T | null;
  loading: boolean;
  error: Error | null;
  reload: () => unknown;
}

export const dashboardKey: InjectionKey<Resource<Dashboard>> =
  Symbol("dashboard");
export const projectKey: InjectionKey<Resource<ProjectDetails>> =
  Symbol("project");

export function useDashboard() {
  return inject(dashboardKey)!;
}

export function useProject() {
  const project = inject(projectKey)!;
  const dashboard = inject(dashboardKey)!;
  return {
    project,
    reload() {
      project.reload();
      dashboard.reload();
    },
  };
}

export function portalMethod(portal: Portal, method: string) {
  return `/api/v2/method/project_management.api.${portal}.${method}`;
}

const statusThemes: Record<
  string,
  "gray" | "blue" | "green" | "amber" | "red"
> = {
  Planning: "gray",
  Open: "gray",
  "In Progress": "blue",
  Submitted: "blue",
  "On Hold": "amber",
  "Changes Requested": "amber",
  Blocked: "red",
  Completed: "green",
  Accepted: "green",
};

export function statusTheme(status?: string) {
  return (status && statusThemes[status]) || "gray";
}

export function formatDate(value?: string | null) {
  return value ? dayjs(value).format("D MMM YYYY") : "—";
}

export function formatDateTime(value?: string | null) {
  return value ? dayjs(value).format("D MMM YYYY, h:mm a") : "—";
}

export function plainText(html?: string | null) {
  return html
    ? new DOMParser()
        .parseFromString(html, "text/html")
        .body.textContent?.trim() ?? ""
    : "";
}

export const tableColumns = {
  base: ["minmax(0,1fr)", "8rem"],
  md: ["minmax(0,1fr)", "9rem", "8rem", "8rem"],
};

export function deliverableColumns(actionsWidth: string) {
  return {
    base: ["minmax(0,1fr)", actionsWidth],
    md: ["minmax(0,1fr)", "9rem", "8rem", "8rem"],
  };
}

const loginUrl = "/login?redirect-to=/portal/";

export function redirectToLogin() {
  window.location.replace(loginUrl);
}

export function useLogout() {
  return useCall({
    url: "/api/v2/method/logout",
    method: "POST",
    immediate: false,
    onSuccess: redirectToLogin,
  });
}

const phoneQuery = window.matchMedia("(max-width: 767px)");
export const isPhone = ref(phoneQuery.matches);
phoneQuery.addEventListener(
  "change",
  (event) => (isPhone.value = event.matches)
);

export function useDarkMode() {
  const { resolvedColorScheme, setColorScheme } = useColorScheme();
  return computed({
    get: () => resolvedColorScheme.value === "dark",
    set: (dark: boolean) => setColorScheme(dark ? "dark" : "light"),
  });
}

export const touchSize = computed(() => (isPhone.value ? "md" : "sm"));
export const primaryTouchSize = computed(() => (isPhone.value ? "lg" : "sm"));
