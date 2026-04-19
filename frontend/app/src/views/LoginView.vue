<script setup lang="ts">
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import apiClient from '@/api/axios';
import BaseButton from '@/components/BaseButton.vue';

const router = useRouter();
const username = ref('');
const password = ref('');

const onLogin = async () => {
  const params = new URLSearchParams();
  params.append('username', username.value);
  params.append('password', password.value);
  
  try {
    const res = await apiClient.post('/login', params, {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    });
    localStorage.setItem('token', res.data.access_token);
    router.push('/');
  } catch (error: any) {
    console.error('Login Error Details:', error.response?.data);
    alert('ログインに失敗しました');
  }
};
</script>

<template>
  <div class="login-container">
    <h2>ログイン</h2>
    <div class="form-group">
      <input v-model="username" placeholder="ユーザー名" />
    </div>
    <div class="form-group">
      <input v-model="password" type="password" placeholder="パスワード" />
    </div>
    <BaseButton label="ログイン" @click="onLogin" />
  </div>
</template>

<style scoped>
.login-container {
  max-width: 400px;
  margin: 50px auto;
  padding: 20px;
  border: 1px solid #ddd;
  border-radius: 8px;
}
.form-group {
  margin-bottom: 15px;
}
input {
  width: 100%;
  padding: 8px;
  box-sizing: border-box;
}
</style>