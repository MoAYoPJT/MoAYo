# 데이터베이스 마이그레이션 가이드

## 신뢰도 점수 시스템 및 is_liked 컬럼 추가 마이그레이션

### 변경 사항
1. `post_likes` 테이블에 `is_liked`, `updated_at` 컬럼 추가
2. `comment_likes` 테이블에 `is_liked`, `updated_at` 컬럼 추가
3. 신뢰도 점수 증가 로직: 10, 50, 100, 500, 1000 좋아요 달성 시 1점씩 증가

### 로컬 개발 환경에서 마이그레이션 실행

```bash
cd backend
alembic upgrade head
```

### 배포 서버에 마이그레이션 반영 방법

#### 방법 1: 직접 실행 (권장)
```bash
# 서버에 SSH 접속
ssh user@server

# 프로젝트 디렉토리로 이동
cd /path/to/project/backend

# 마이그레이션 실행
alembic upgrade head
```

#### 방법 2: Docker 컨테이너 내부에서 실행
```bash
# 실행 중인 백엔드 컨테이너에 접속
docker exec -it <backend_container_name> bash

# 마이그레이션 실행
cd /app
alembic upgrade head
```

#### 방법 3: CI/CD 파이프라인에 통합
Jenkinsfile이나 GitHub Actions 등에 마이그레이션 단계 추가:

```groovy
// Jenkinsfile 예시
stage('Database Migration') {
    steps {
        sh '''
            cd backend
            alembic upgrade head
        '''
    }
}
```

### 마이그레이션 롤백 (필요한 경우)

```bash
# 이전 버전으로 롤백
alembic downgrade -1

# 특정 리비전으로 롤백
alembic downgrade <revision_id>
```

### 주의사항

1. **백업 필수**: 마이그레이션 실행 전 데이터베이스 백업
2. **다운타임**: 마이그레이션은 테이블에 락을 걸 수 있으므로, 운영 환경에서는 다운타임을 고려
3. **기존 데이터**: 기존 `post_likes`, `comment_likes` 레코드는 모두 `is_liked=True`로 설정됨

### 검증

마이그레이션 후 다음을 확인:

```sql
-- 컬럼이 추가되었는지 확인
SELECT column_name, data_type, column_default 
FROM information_schema.columns 
WHERE table_name IN ('post_likes', 'comment_likes')
AND column_name IN ('is_liked', 'updated_at');

-- 기존 데이터가 올바르게 설정되었는지 확인
SELECT COUNT(*) FROM post_likes WHERE is_liked = true;
SELECT COUNT(*) FROM comment_likes WHERE is_liked = true;
```

