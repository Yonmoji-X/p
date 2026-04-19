<script setup lang="ts">
import type { Post } from '@/types';

defineProps<{
  post: Post;
}>();
</script>

<template>
  <div class="post-card">
    <div class="user-info">
      <span class="username">@{{ post.user.username }}</span>
      <span class="date">{{ new Date(post.created_at).toLocaleString() }}</span>
    </div>
    <p class="content">{{ post.content }}</p>
  </div>
</template>

<style scoped>
.post-card {
  border-bottom: 1px solid #eff3f4;
  padding: 12px;
}
.username { font-weight: bold; margin-right: 8px; }
.date { color: #536471; font-size: 0.9em; }
.content { margin-top: 4px; white-space: pre-wrap; }
</style>