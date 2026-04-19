from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from .models import User, Post
from .auth import get_password_hash

async def create_user(db: AsyncSession, user_in):
    db_user = User(username=user_in.username, hashed_password=get_password_hash(user_in.password))
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user

async def get_posts(db: AsyncSession):
    result = await db.execute(select(Post).options(selectinload(Post.user)).order_by(Post.created_at.desc()))
    return result.scalars().all()

async def create_post(db: AsyncSession, post_in, user_id: int):
    db_post = Post(content=post_in.content, user_id=user_id)
    db.add(db_post)
    await db.commit()
    await db.refresh(db_post)
    return db_post