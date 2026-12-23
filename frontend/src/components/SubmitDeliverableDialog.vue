<script setup lang="ts">
import { computed, reactive, watch } from "vue";
import {
	Button,
	Checkbox,
	Dialog,
	ErrorMessage,
	FileUploader,
	FormControl,
	toast,
	useCall,
} from "frappe-ui";
import { plainText, portalMethod, primaryTouchSize, type Deliverable, type Task } from "../portal";

const props = defineProps<{
	projectName: string;
	tasks: Task[];
	resubmit?: Deliverable | null;
}>();

const emit = defineEmits<{ submitted: [] }>();

const open = defineModel<boolean>("open", { required: true });

const form = reactive({
	deliverable_name: "",
	description: "",
	task_names: [] as string[],
	file_url: "",
	file_name: "",
});

const formError = computed(() => {
	if (!form.file_url) return "Upload a file.";
	if (props.resubmit) return "";
	if (!form.deliverable_name.trim()) return "Enter a deliverable name.";
	if (!form.task_names.length) return "Select at least one completed task.";
	return "";
});

const completedTasks = computed(() =>
	props.tasks.filter((task) => task.status === "Completed" && !task.is_submitted)
);

const submit = useCall<unknown, Record<string, string>>({
	url: computed(() =>
		portalMethod("vendor", props.resubmit ? "resubmit_deliverable" : "submit_deliverable")
	),
	method: "POST",
	immediate: false,
	onSuccess: () => {
		toast.success(props.resubmit ? "Deliverable resubmitted" : "Deliverable submitted");
		emit("submitted");
	},
});

watch(open, (isOpen) => {
	if (isOpen) {
		Object.assign(form, {
			deliverable_name: "",
			description: "",
			task_names: [],
			file_url: "",
			file_name: "",
		});
		submit.reset();
	}
});

function toggleTask(taskName: string, checked?: boolean | 1 | 0) {
	form.task_names = checked
		? [...form.task_names, taskName]
		: form.task_names.filter((name) => name !== taskName);
}

async function save({ close }: { close: () => void }) {
	if (formError.value) {
		return;
	}
	const params: Record<string, string> = props.resubmit
		? {
				project_name: props.projectName,
				deliverable_name: props.resubmit.name,
				file_url: form.file_url,
		  }
		: {
				project_name: props.projectName,
				deliverable_name: form.deliverable_name.trim(),
				description: form.description,
				file_url: form.file_url,
				task_names: JSON.stringify(form.task_names),
		  };
	try {
		await submit.submit(params);
		close();
	} catch {
		return;
	}
}
</script>

<template>
	<Dialog
		v-model:open="open"
		:title="resubmit ? `Resubmit ${resubmit.deliverable_name}` : 'Submit deliverable'"
		size="lg"
		:actions="[
			{
				label: resubmit ? 'Resubmit' : 'Submit',
				variant: 'solid',
				theme: 'gray',
				disabled: !!formError,
				size: primaryTouchSize,
				onClick: save,
			},
		]"
	>
		<div class="space-y-4">
			<template v-if="!resubmit">
				<FormControl v-model="form.deliverable_name" label="Deliverable name" required />
				<FormControl
					v-model="form.description"
					type="textarea"
					label="Description"
					:rows="3"
				/>
				<div class="space-y-2">
					<p class="text-sm text-ink-gray-6">Completed tasks</p>
					<p v-if="!completedTasks.length" class="text-p-sm text-ink-gray-5">
						You have no completed tasks that are not already part of a deliverable.
					</p>
					<Checkbox
						v-for="task in completedTasks"
						:key="task.name"
						:label="task.task_title"
						:model-value="form.task_names.includes(task.name)"
						@update:model-value="(checked) => toggleTask(task.name, checked)"
					/>
				</div>
			</template>
			<p
				v-else-if="resubmit.client_feedback"
				class="whitespace-pre-line text-p-base text-ink-gray-7"
			>
				{{ plainText(resubmit.client_feedback) }}
			</p>

			<FileUploader
				@success="
					(file) =>
						Object.assign(form, { file_url: file.file_url, file_name: file.file_name })
				"
			>
				<template #default="{ openFileSelector, uploading, progress, error }">
					<div class="space-y-2">
						<p class="text-sm text-ink-gray-6">File</p>
						<div class="flex items-center gap-3">
							<Button
								:label="
									uploading
										? `Uploading ${progress}%`
										: form.file_url
										? 'Replace file'
										: 'Upload file'
								"
								icon-left="lucide-upload"
								:size="primaryTouchSize"
								:loading="uploading"
								@click="openFileSelector"
							/>
							<span v-if="form.file_name" class="truncate text-sm text-ink-gray-7">{{
								form.file_name
							}}</span>
						</div>
						<ErrorMessage v-if="error" :message="error" />
					</div>
				</template>
			</FileUploader>

			<ErrorMessage v-if="submit.error" :message="submit.error.message" />
		</div>
	</Dialog>
</template>
