<script setup lang="ts">
import { computed } from "vue";
import {
	Breadcrumbs,
	PageHeader,
	PageHeaderBackButton,
	PageHeaderMobile,
	type BreadcrumbsProps,
} from "frappe-ui";
import { isPhone } from "../portal";

const props = defineProps<{ crumbs: BreadcrumbsProps["items"]; backRoute?: string }>();

defineSlots<{ actions?: (props: { compact: boolean }) => any }>();

const title = computed(() => props.crumbs.at(-1)?.label ?? "");
</script>

<template>
	<PageHeaderMobile v-if="isPhone" :title="title">
		<template v-if="backRoute" #prefix>
			<PageHeaderBackButton :fallback-route="backRoute" />
		</template>
		<template v-if="$slots.actions" #suffix>
			<slot name="actions" :compact="true" />
		</template>
	</PageHeaderMobile>
	<PageHeader v-else>
		<Breadcrumbs :items="crumbs" />
		<slot name="actions" :compact="false" />
	</PageHeader>
</template>
