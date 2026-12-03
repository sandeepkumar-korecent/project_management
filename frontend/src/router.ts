
import { createRouter, createWebHistory } from 'vue-router'

export const router = createRouter({
  history: createWebHistory('/portal'),

  routes: [
    {
      path: '/',
      component: () => import('./pages/Home.vue')
    },
    {
      path: '/login',
      component: () => import('./pages/Login.vue')
    },
    {
      path: '/client/dashboard',
      component: () => import('./pages/client/Dashboard.vue')
    },
    {
      path: '/client/project/:projectName',
      component: () => import('./pages/client/ProjectDetails.vue'),
      redirect: to => ({
        path: `/client/project/${encodeURIComponent(String(to.params.projectName))}/overview`
      }),
      children: [
        {
          path: 'overview',
          name: 'ClientProjectOverview',
          component: () => import('./pages/client/project/Overview.vue')
        },
        {
          path: 'members',
          name: 'ClientProjectMembers',
          component: () => import('./pages/client/project/ClientMembers.vue')
        },
        {
          path: 'tasks',
          name: 'ClientProjectTasks',
          component: () => import('./pages/client/project/TasksComments.vue')
        },
        {
          path: 'deliverables',
          name: 'ClientProjectDeliverables',
          component: () => import('./pages/client/project/Deliverables.vue')
        }
      ]
    },
    {
      path: '/vendor/dashboard',
      component: () => import('./pages/vendor/Dashboard.vue')
    },
    {
      path: '/vendor/project/:projectName',
      component: () => import('./pages/vendor/ProjectDetails.vue'),
      redirect: to => ({
        path: `/vendor/project/${encodeURIComponent(String(to.params.projectName))}/overview`
      }),
      children: [
        {
          path: 'overview',
          name: 'VendorProjectOverview',
          component: () => import('./pages/vendor/project/Overview.vue')
        },
        {
          path: 'tasks',
          name: 'VendorProjectTasks',
          component: () => import('./pages/vendor/project/Tasks.vue')
        },
        {
          path: 'submit-deliverable',
          name: 'VendorSubmitDeliverable',
          component: () => import('./pages/vendor/project/SubmitDeliverable.vue')
        },
        {
          path: 'deliverables',
          name: 'VendorSubmittedDeliverables',
          component: () => import('./pages/vendor/project/SubmittedDeliverables.vue')
        }
      ]
    },
    {
      path: '/:pathMatch(.*)*',
      component: () => import('./pages/NotFound.vue')
    }
  ]
})
