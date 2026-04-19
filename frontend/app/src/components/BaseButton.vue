<script setup lang="ts">
defineProps<{
  label: string;
  disabled?: boolean;
}>();
</script>

<template>
  <button :disabled="disabled" class="base-button">
    {{ label }}
  </button>
</template>

<style scoped>
.base-button {
  background-color: #1d9bf0;
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 9999px;
  font-weight: bold;
  cursor: pointer;
}
.base-button:disabled {
  opacity: 0.5;
}
</style>