# 練習用
<pre>
.
├── docker-compose.yml
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app/
│       ├── main.py          # アプリ起動・Router登録
│       ├── database.py      # AsyncEngine, AsyncSession, Baseの設定
│       ├── models.py        # SQLAlchemy 2.0 (Mapped型) によるDB定義
│       ├── schemas.py       # Pydanticモデル (Request/Response型)
│       ├── auth.py          # JWT発行・検証、パスワードハッシュ化
│       ├── dependencies.py  # get_db, get_current_user (DI用)
│       └── crud.py          # 非同期SQLロジック (select, insert)
└── frontend/
    ├── Dockerfile
    ├── index.html
    ├── src/
    │   ├── main.js
    │   ├── App.vue          # ログイン・投稿・一覧表示を1枚に凝縮
    │   └── api.js           # Axiosの設定（Bearerトークンの付与）
    └── package.json
</pre>