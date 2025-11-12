# MissingGreenlet 에러 원인 및 해결 방법

## 문제 개요

댓글 관련 API (생성, 조회, 수정)에서 `sqlalchemy.exc.MissingGreenlet` 에러가 발생했습니다.

## 에러 메시지

```
sqlalchemy.exc.MissingGreenlet: greenlet_spawn has not been called; can't call await_only() here. 
Was IO attempted in an unexpected place?
```

## 발생 원인

### 1. Lazy Loading 문제

SQLAlchemy의 **lazy loading**은 관계(relationship)에 접근할 때 자동으로 데이터베이스 쿼리를 실행합니다. 

**문제가 발생한 코드:**
```python
async def _build_comment_response(comment: Comment) -> CommentResponse:
    replies = []
    for reply in comment.replies:  # ❌ 여기서 lazy loading 발생!
        replies.append(await _build_comment_response(reply))
```

### 2. 비동기 컨텍스트에서의 동기 쿼리 실행

- `AsyncSession`을 사용하는 비동기 환경에서
- `comment.replies`에 접근할 때 lazy loading이 **동기 쿼리**를 실행하려고 시도
- 비동기 세션에서는 모든 쿼리가 `await`를 통해 실행되어야 하는데, lazy loading은 동기적으로 실행되려고 해서 에러 발생

### 3. 발생 시나리오

1. 댓글을 조회할 때 `user`와 `replies` 관계를 미리 로드하지 않음
2. `_build_comment_response` 함수에서 `comment.replies`에 접근
3. SQLAlchemy가 lazy loading으로 자동 쿼리 실행 시도
4. 비동기 세션 컨텍스트에서 동기 쿼리 실행 시도 → `MissingGreenlet` 에러

## 해결 방법

### 핵심 원칙: **Eager Loading (즉시 로딩)**

관계를 사용하기 전에 미리 로드해야 합니다. SQLAlchemy에서는 `joinedload`와 `selectinload`를 사용합니다.

### 1. 댓글 생성 (`create_comment`)

**수정 전:**
```python
db.add(new_comment)
await db.commit()
await db.refresh(new_comment)
return await _build_comment_response(new_comment)  # ❌ 관계가 로드되지 않음
```

**수정 후:**
```python
db.add(new_comment)
await db.commit()
await db.refresh(new_comment)

# 관계를 포함해서 댓글 다시 조회 (lazy loading 방지)
query = select(Comment).options(
    joinedload(Comment.user),
    selectinload(Comment.replies).joinedload(Comment.user)
).where(Comment.id == new_comment.id)

result = await db.execute(query)
comment_with_relations = result.scalar_one()

return await _build_comment_response(comment_with_relations)  # ✅ 관계가 미리 로드됨
```

### 2. 댓글 조회 (`get_comments_by_post`)

**수정 전:**
```python
query = select(Comment).where(
    Comment.post_id == post_id,
    Comment.parent_comment_id.is_(None)
)
# ❌ 관계를 로드하지 않음
```

**수정 후:**
```python
# 모든 댓글을 조회하고 관계를 미리 로드 (lazy loading 방지)
all_comments_query = select(Comment).options(
    joinedload(Comment.user),
    selectinload(Comment.replies).joinedload(Comment.user)
).where(Comment.post_id == post_id)

all_comments_result = await db.execute(all_comments_query)
all_comments = all_comments_result.scalars().unique().all()

# 최상위 댓글만 필터링 (Python에서 필터링)
comments = [c for c in all_comments if c.parent_comment_id is None]
```

### 3. 댓글 수정 (`update_comment`)

**수정 후:**
```python
# 업데이트된 댓글의 post_id를 가져와서 해당 게시글의 모든 댓글을 조회
post_id_query = select(Comment.post_id).where(Comment.id == comment_id)
post_id_result = await db.execute(post_id_query)
post_id = post_id_result.scalar_one()

# 해당 게시글의 모든 댓글을 조회하고 관계를 미리 로드
all_comments_query = select(Comment).options(
    joinedload(Comment.user),
    selectinload(Comment.replies).joinedload(Comment.user)
).where(Comment.post_id == post_id)

all_comments_result = await db.execute(all_comments_query)
all_comments = all_comments_result.scalars().unique().all()

# 업데이트된 댓글 찾기
updated_comment = next((c for c in all_comments if c.id == comment_id), None)
```

## SQLAlchemy 옵션 설명

### `joinedload`
- JOIN을 사용하여 관계를 한 번에 로드
- 1:1 또는 N:1 관계에 적합
- 예: `joinedload(Comment.user)` - 댓글 작성자 정보

### `selectinload`
- 별도의 SELECT 쿼리로 관계를 로드
- 1:N 또는 N:N 관계에 적합
- 예: `selectinload(Comment.replies)` - 댓글의 답글들

### 중첩된 관계 로드
```python
selectinload(Comment.replies).joinedload(Comment.user)
```
- `replies`를 `selectinload`로 로드하고
- 각 `reply`의 `user`는 `joinedload`로 로드

## 주의사항

1. **비동기 세션에서는 항상 관계를 미리 로드**
   - `AsyncSession`을 사용할 때는 lazy loading이 작동하지 않음
   - 관계를 사용하기 전에 반드시 `joinedload` 또는 `selectinload`로 로드

2. **재귀적 관계 처리**
   - 답글의 답글(중첩된 replies)도 고려해야 함
   - `_build_comment_response`가 재귀적으로 호출되므로 모든 레벨의 관계를 로드해야 함

3. **성능 고려**
   - 모든 관계를 로드하면 쿼리 수가 증가할 수 있음
   - 필요한 관계만 선택적으로 로드하는 것이 좋음

## 참고 자료

- [SQLAlchemy AsyncSession 문서](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html)
- [Eager Loading 문서](https://docs.sqlalchemy.org/en/20/orm/queryguide/relationships.html#eager-loading)

