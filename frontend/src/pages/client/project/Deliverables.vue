<script setup lang="ts">
import { computed, ref } from "vue";
import { Badge, Button, Dialog, ErrorMessage, Textarea, toast, useCall } from "frappe-ui";
import { List, ListCell, ListHeader, ListHeaderCell, ListRow, ListRows } from "frappe-ui/list";
import StatusBadge from "../../../components/StatusBadge.vue";
import EmptyState from "../../../components/EmptyState.vue";
import {
	deliverableColumns,
	primaryTouchSize,
	touchSize,
	formatDate,
	formatDateTime,
	plainText,
	portalMethod,
	useProject,
	type Deliverable,
} from "../../../portal";

const { project, reload } = useProject();

const activeDeliverable = ref<Deliverable | null>(null);
const reviewOpen = ref(false);
const feedback = ref("");

const canReview = computed(() => activeDeliverable.value?.status === "Submitted");

const review = useCall<unknown, { deliverable_name: string; decision: string; feedback: string }>({
	url: portalMethod("client", "review_deliverable"),
	method: "POST",
	immediate: false,
	onSuccess: () => {
		toast.success("Review saved");
		reload();
	},
});

function openReview(deliverable: Deliverable) {
	activeDeliverable.value = deliverable;
	feedback.value = "";
	review.reset();
	reviewOpen.value = true;
}

async function submitReview(decision: "Accepted" | "Changes Requested") {
	try {
		await review.submit({
			deliverable_name: activeDeliverable.value!.name,
			decision,
			feedback: feedback.value.trim(),
		});
		reviewOpen.value = false;
	} catch {
		return;
	}
}
</script>

<template>
	<section v-if="project.data" class="space-y-3">
		<h2 class="text-lg font-semibold text-ink-gray-8">
			Deliverables
			<span class="ml-1 text-base font-normal text-ink-gray-5">{{
				project.data.deliverables.length
			}}</span>
		</h2>

		<EmptyState
			v-if="!project.data.deliverables.length"
			icon="lucide-package"
			title="No deliverables yet"
			description="Deliverables the vendor submits show up here for your review."
		/>
		<List v-else :columns="deliverableColumns('4.5rem')" :row-height="56">
			<ListHeader>
				<ListHeaderCell>Deliverable</ListHeaderCell>
				<ListHeaderCell class="max-md:hidden">Status</ListHeaderCell>
				<ListHeaderCell class="max-md:hidden">Submitted</ListHeaderCell>
				<ListHeaderCell />
			</ListHeader>
			<ListRows :items="project.data.deliverables" row-key="name" v-slot="{ item, value }">
				<ListRow :value="value">
					<ListCell>
						<div class="min-w-0">
							<p class="truncate text-base text-ink-gray-8">
								{{ item.deliverable_name }}
							</p>
							<div class="mt-1.5 flex min-w-0 items-center gap-2">
								<StatusBadge class="md:hidden" :status="item.status" />
								<p class="truncate text-sm tabular-nums text-ink-gray-5">
									{{ item.name }}
								</p>
							</div>
						</div>
					</ListCell>
					<ListCell class="max-md:hidden"
						><StatusBadge :status="item.status"
					/></ListCell>
					<ListCell class="text-sm text-ink-gray-7 max-md:hidden">
						{{ formatDate(item.submitted_on) }}
					</ListCell>
					<ListCell class="justify-end">
						<Button
							:label="item.status === 'Submitted' ? 'Review' : 'View'"
							:variant="item.status === 'Submitted' ? 'solid' : 'subtle'"
							theme="gray"
							:size="touchSize"
							@click="openReview(item)"
						/>
					</ListCell>
				</ListRow>
			</ListRows>
		</List>

		<Dialog
			v-model:open="reviewOpen"
			:title="activeDeliverable?.deliverable_name"
			size="xl"
			:actions="
				canReview
					? [
							{
								label: 'Request changes',
								variant: 'subtle',
								theme: 'red',
								disabled: !feedback.trim(),
								onClick: () => submitReview('Changes Requested'),
								size: primaryTouchSize,
							},
							{
								label: 'Accept',
								variant: 'solid',
								theme: 'gray',
								onClick: () => submitReview('Accepted'),
								size: primaryTouchSize,
							},
					  ]
					: []
			"
		>
			<div v-if="activeDeliverable" class="space-y-5">
				<div class="flex flex-wrap items-center gap-x-4 gap-y-2 text-sm text-ink-gray-5">
					<StatusBadge :status="activeDeliverable.status" />
					<span>Submitted {{ formatDateTime(activeDeliverable.submitted_on) }}</span>
				</div>

				<p
					v-if="activeDeliverable.description"
					class="whitespace-pre-line text-p-base text-ink-gray-7"
				>
					{{ plainText(activeDeliverable.description) }}
				</p>

				<div v-if="activeDeliverable.tasks?.length" class="space-y-2">
					<p class="text-sm text-ink-gray-6">Linked tasks</p>
					<div class="flex flex-wrap gap-2">
						<Badge
							v-for="task in activeDeliverable.tasks"
							:key="task.name"
							:label="task.task_title"
							theme="gray"
							variant="outline"
						/>
					</div>
				</div>

				<Button
					v-if="activeDeliverable.file"
					label="Open file"
					icon-left="lucide-paperclip"
					:link="activeDeliverable.file"
				/>

				<div v-if="activeDeliverable.client_feedback" class="space-y-2">
					<p class="text-sm text-ink-gray-6">Your feedback</p>
					<p class="whitespace-pre-line text-p-base text-ink-gray-7">
						{{ plainText(activeDeliverable.client_feedback) }}
					</p>
				</div>

				<Textarea
					v-if="canReview"
					v-model="feedback"
					label="Feedback"
					description="Required when you request changes."
					:rows="4"
				/>
				<ErrorMessage v-if="review.error" :message="review.error.message" />
			</div>
		</Dialog>
	</section>
</template>
