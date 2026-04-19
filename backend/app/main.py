from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from .database import get_db, engine, Base
from . import crud, schemas, auth, dependencies

app = FastAPI()

# CORS設定（Vueとの連携に必須）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.post("/register", response_model=schemas.UserResponse)
async def register(user: schemas.UserCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_user(db, user)

@app.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: AsyncSession = Depends(get_db)):
    # ユーザー検証ロジックを簡略化して記述
    from .models import User
    from sqlalchemy import select
    res = await db.execute(select(User).where(User.username == form_data.username))
    user = res.scalar_one_or_none()
    if not user or not auth.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    access_token = auth.create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/posts", response_model=list[schemas.PostResponse])
async def read_posts(db: AsyncSession = Depends(get_db)):
    return await crud.get_posts(db)

@app.post("/posts", response_model=schemas.PostResponse)
async def create_post(
    post: schemas.PostCreate, 
    db: AsyncSession = Depends(get_db), 
    current_user = Depends(dependencies.get_current_user)
):
    return await crud.create_post(db, post, current_user.id)