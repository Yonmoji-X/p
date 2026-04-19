<template>
  <header class="header">
    <nav>
      <RouterLink to="/">ホーム</RouterLink> |
      <RouterLink to="/login">ログイン</RouterLink>
    </nav>
  </header>
  <RouterView />
</template>

<style>
body { margin: 0; font-family: sans-serif; }
.header { padding: 16px; border-bottom: 1px solid #eff3f4; }
</style>