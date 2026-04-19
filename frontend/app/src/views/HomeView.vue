<script setup lang="ts">
import { ref, onMounted } from 'vue';
import apiClient from '@/api/axios';
import type { Post } from '@/types';
import PostCard from '@/components/PostCard.vue';
import BaseButton from '@/components/BaseButton.vue';

const posts = ref<Post[]>([]);
const newPostContent = ref('');
const isLoggedIn = !!localStorage.getItem('token');

const fetchPosts = async () => {
  try {
    const response = await apiClient.get<Post[]>('/posts');
    posts.value = response.data;
  } catch (error) {
    console.error('Failed to fetch posts', error);
  }
};

const submitPost = async () => {
  if (!newPostContent.value) return;
  await apiClient.post('/posts', { content: newPostContent.value });
  newPostContent.value = '';
  await fetchPosts();
};

onMounted(fetchPosts);
</script>

<template>
  <main>
    <div v-if="isLoggedIn" class="post-form">
      <textarea v-model="newPostContent" placeholder="いまどうしてる？"></textarea>
      <BaseButton label="ポストする" :disabled="!newPostContent" @click="submitPost" />
    </div>
    
    <div class="timeline">
      <PostCard v-for="post in posts" :key="post.id" :post="post" />
    </div>
  </main>
</template>

<style scoped>
.post-form { padding: 16px; border-bottom: 1px solid #eff3f4; }
textarea { width: 100%; border: none; font-size: 1.2em; outline: none; resize: none; }
</style>