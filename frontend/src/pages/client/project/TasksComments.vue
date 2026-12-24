<script setup lang="ts">
import { ref } from "vue";
import {
	Avatar,
	Button,
	Dialog,
	ErrorMessage,
	LoadingText,
	Progress,
	Textarea,
	toast,
	useCall,
} from "frappe-ui";
import { List, ListCell, ListHeader, ListHeaderCell, ListRow, ListRows } from "frappe-ui/list";
import StatusBadge from "../../../components/StatusBadge.vue";
import EmptyState from "../../../components/EmptyState.vue";
import {
	formatDate,
	formatDateTime,
	portalMethod,
	primaryTouchSize,
	tableColumns,
	useProject,
	type Task,
} from "../../../portal";

interface Comment {
	name: string;
	content: string;
	comment_by: string;
	full_name?: string;
	creation: string;
}

const { project } = useProject();

const activeTask = ref<Task | null>(null);
const commentsOpen = ref(false);
const newComment = ref("");

const comments = useCall<Comment[], { reference_doctype: string; reference_name: string }>({
	url: portalMethod("client", "get_comments"),
	params: () => ({ reference_doctype: "Task", reference_name: activeTask.value?.name ?? "" }),
	immediate: false,
});

const addComment = useCall<
	unknown,
	{ reference_doctype: string; reference_name: string; content: string }
>({
	url: portalMethod("client", "add_comment"),
	method: "POST",
	immediate: false,
	onSuccess: () => {
		newComment.value = "";
		toast.success("Comment posted");
		comments.reload();
	},
});

function openComments(task: Task) {
	activeTask.value = task;
	newComment.value = "";
	commentsOpen.value = true;
	comments.reload();
}

async function postComment() {
	if (!activeTask.value || !newComment.value.trim()) {
		return;
	}
	try {
		await addComment.submit({
			reference_doctype: "Task",
			reference_name: activeTask.value.name,
			content: newComment.value.trim(),
		});
	} catch {
		return;
	}
}
</script>

<template>
	<section v-if="project.data" class="space-y-3">
		<h2 class="text-lg font-semibold text-ink-gray-8">
			Tasks
			<span class="ml-1 text-base font-normal text-ink-gray-5">{{
				project.data.tasks.length
			}}</span>
		</h2>

		<EmptyState
			v-if="!project.data.tasks.length"
			icon="lucide-list-checks"
			title="No tasks yet"
		/>
		<List v-else :columns="tableColumns" :row-height="56" class="-mx-3 list-row-px-3">
			<ListHeader>
				<ListHeaderCell>Task</ListHeaderCell>
				<ListHeaderCell>Status</ListHeaderCell>
				<ListHeaderCell class="max-md:hidden">Due</ListHeaderCell>
				<ListHeaderCell class="max-md:hidden">Progress</ListHeaderCell>
			</ListHeader>
			<ListRows :items="project.data.tasks" row-key="name" v-slot="{ item, value }">
				<ListRow :value="value" @click="openComments(item)">
					<ListCell>
						<div class="min-w-0">
							<p class="truncate text-base text-ink-gray-8">{{ item.task_title }}</p>
							<p class="mt-1.5 text-sm tabular-nums text-ink-gray-5">
								{{ item.name }}
							</p>
						</div>
					</ListCell>
					<ListCell><StatusBadge :status="item.status" /></ListCell>
					<ListCell class="text-sm text-ink-gray-7 max-md:hidden">{{
						formatDate(item.due_date)
					}}</ListCell>
					<ListCell class="gap-2 max-md:hidden">
						<Progress :value="item.progress ?? 0" size="sm" class="flex-1" />
						<span class="w-9 text-right text-sm tabular-nums text-ink-gray-5">
							{{ Math.round(item.progress ?? 0) }}%
						</span>
					</ListCell>
				</ListRow>
			</ListRows>
		</List>

		<Dialog v-model:open="commentsOpen" :title="activeTask?.task_title" size="xl">
			<div class="space-y-5">
				<div class="flex flex-wrap items-center gap-x-4 gap-y-2 text-sm text-ink-gray-5">
					<StatusBadge :status="activeTask?.status" />
					<span>Start {{ formatDate(activeTask?.start_date) }}</span>
					<span>Due {{ formatDate(activeTask?.due_date) }}</span>
				</div>

				<ErrorMessage v-if="comments.error" :message="comments.error.message" />
				<LoadingText v-else-if="comments.loading && !comments.data" />
				<p v-else-if="!comments.data?.length" class="text-p-sm text-ink-gray-5">
					No comments yet. Start the conversation below.
				</p>
				<ul v-else class="divide-y divide-outline-gray-1">
					<li
						v-for="comment in comments.data"
						:key="comment.name"
						class="flex gap-3 py-3"
					>
						<Avatar :label="comment.full_name || comment.comment_by" size="md" />
						<div class="min-w-0 flex-1">
							<div
								class="flex flex-wrap items-baseline justify-between gap-x-3 gap-y-1"
							>
								<p class="truncate text-base font-medium text-ink-gray-8">
									{{ comment.full_name || comment.comment_by }}
								</p>
								<p class="text-sm text-ink-gray-5 max-md:ml-auto">
									{{ formatDateTime(comment.creation) }}
								</p>
							</div>
							<p class="mt-1.5 whitespace-pre-line text-p-base text-ink-gray-7">
								{{ comment.content }}
							</p>
						</div>
					</li>
				</ul>

				<form class="space-y-3" @submit.prevent="postComment">
					<Textarea v-model="newComment" label="Add a comment" :rows="3" />
					<ErrorMessage v-if="addComment.error" :message="addComment.error.message" />
					<div class="flex justify-end">
						<Button
							label="Post comment"
							variant="solid"
							theme="gray"
							type="submit"
							:size="primaryTouchSize"
							:loading="addComment.loading"
							:disabled="!newComment.trim()"
						/>
					</div>
				</form>
			</div>
		</Dialog>
	</section>
</template>
