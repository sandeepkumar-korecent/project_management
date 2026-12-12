import { createRouter, createWebHistory } from "vue-router";

export const router = createRouter({
  history: createWebHistory("/portal"),

  routes: [
    {
      path: "/",
      component: () => import("./pages/Home.vue"),
    },
    {
      path: "/client",
      component: () => import("./pages/PortalLayout.vue"),
      props: { portal: "client" },
      children: [
        {
          path: "dashboard",
          component: () => import("./pages/client/Dashboard.vue"),
        },
        {
          path: "projects",
          component: () => import("./pages/Projects.vue"),
          props: { portal: "client" },
        },
        {
          path: "account",
          component: () => import("./pages/Account.vue"),
          props: { portal: "client" },
        },
        {
          path: "project/:projectName",
          component: () => import("./pages/ProjectDetails.vue"),
          props: { portal: "client" },
          redirect: { name: "ClientProjectOverview" },
          children: [
            {
              path: "overview",
              name: "ClientProjectOverview",
              component: () => import("./pages/project/Overview.vue"),
            },
            {
              path: "members",
              name: "ClientProjectMembers",
              component: () =>
                import("./pages/client/project/ClientMembers.vue"),
            },
            {
              path: "tasks",
              name: "ClientProjectTasks",
              component: () =>
                import("./pages/client/project/TasksComments.vue"),
            },
            {
              path: "deliverables",
              name: "ClientProjectDeliverables",
              component: () =>
                import("./pages/client/project/Deliverables.vue"),
            },
          ],
        },
      ],
    },
    {
      path: "/vendor",
      component: () => import("./pages/PortalLayout.vue"),
      props: { portal: "vendor" },
      children: [
        {
          path: "dashboard",
          component: () => import("./pages/vendor/Dashboard.vue"),
        },
        {
          path: "projects",
          component: () => import("./pages/Projects.vue"),
          props: { portal: "vendor" },
        },
        {
          path: "account",
          component: () => import("./pages/Account.vue"),
          props: { portal: "vendor" },
        },
        {
          path: "project/:projectName",
          component: () => import("./pages/ProjectDetails.vue"),
          props: { portal: "vendor" },
          redirect: { name: "VendorProjectOverview" },
          children: [
            {
              path: "overview",
              name: "VendorProjectOverview",
              component: () => import("./pages/project/Overview.vue"),
            },
            {
              path: "tasks",
              name: "VendorProjectTasks",
              component: () => import("./pages/vendor/project/Tasks.vue"),
            },
            {
              path: "submit-deliverable",
              redirect: (to) => ({
                name: "VendorSubmittedDeliverables",
                params: to.params,
                query: { submit: "1" },
              }),
            },
            {
              path: "deliverables",
              name: "VendorSubmittedDeliverables",
              component: () =>
                import("./pages/vendor/project/SubmittedDeliverables.vue"),
            },
          ],
        },
      ],
    },
    {
      path: "/:pathMatch(.*)*",
      component: () => import("./pages/NotFound.vue"),
    },
  ],
});
