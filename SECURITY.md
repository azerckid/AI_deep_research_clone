# 보안 가이드 (Security Guide)

## 📋 보안 점검 결과

이 문서는 프로젝트의 보안 상태와 모범 사례를 설명합니다.

## ✅ 적용된 보안 조치

### 1. 환경 변수 관리
- ✅ API 키는 `.env` 파일에서 관리
- ✅ `.env` 파일은 `.gitignore`에 등록되어 Git 추적 제외
- ✅ `.env.example` 파일로 필요한 환경 변수 문서화

### 2. 코드 보안 개선
- ✅ 입력 검증 추가 (쿼리 길이, 타입 체크)
- ✅ ReDoS 공격 방지를 위한 안전한 정규식 사용
- ✅ 파일 경로 조작 방지 (Path Traversal 방어)
- ✅ 에러 로깅 및 안전한 에러 메시지
- ✅ 파일 크기 제한으로 메모리 공격 방지
- ✅ 자동 백업 기능으로 데이터 손실 방지

### 3. 민감 정보 보호
- ✅ Jupyter Notebook 출력 파일 `.gitignore`에 추가
- ✅ 로그 파일 Git 추적 제외
- ✅ 생성된 리포트 파일 Git 추적 제외

## 🔐 환경 설정 방법

### 초기 설정

1. `.env.example` 파일을 복사하여 `.env` 파일 생성:
```bash
cp .env.example .env
```

2. `.env` 파일에 실제 API 키 입력:
```bash
# .env 파일 편집
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxx
FIRECRAWL_API_KEY=fc-xxxxxxxxxxxxx
```

3. 환경 변수 로드 확인:
```bash
# Python에서 확인
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('API keys loaded!' if os.getenv('OPENAI_API_KEY') else 'Error: API keys not found')"
```

## 🛡️ 보안 모범 사례

### API 키 관리
- ❌ **절대 하지 말 것**: API 키를 코드에 직접 하드코딩
- ❌ **절대 하지 말 것**: API 키를 Git에 커밋
- ❌ **절대 하지 말 것**: API 키를 공개 저장소에 업로드
- ✅ **권장**: 환경 변수로 관리
- ✅ **권장**: 프로덕션 환경에서는 Secret Manager 사용

### Jupyter Notebook 사용 시
- ⚠️ 노트북 실행 결과를 Git에 커밋하기 전에 출력 클리어:
```bash
# Jupyter Notebook에서: Cell > All Output > Clear
```
- ⚠️ API 응답에 민감한 정보가 포함될 수 있으므로 주의

### 코드 리뷰 체크리스트
- [ ] API 키나 시크릿이 코드에 없는지 확인
- [ ] `.env` 파일이 `.gitignore`에 포함되었는지 확인
- [ ] 사용자 입력이 적절히 검증되는지 확인
- [ ] 에러 메시지에 민감한 정보가 노출되지 않는지 확인
- [ ] 파일 경로가 적절히 검증되는지 확인

## 🔍 보안 점검 명령어

### Git에 민감 정보가 커밋되었는지 확인:
```bash
# .env 파일 확인
git log --all --full-history -- .env

# API 키 패턴 검색
git log -p | grep -i "api[_-]key"
```

### 이미 커밋된 민감 정보 제거:
```bash
# ⚠️ 주의: 히스토리를 재작성하므로 팀원과 협의 필요
git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch .env" \
  --prune-empty --tag-name-filter cat -- --all
```

## 📝 추가 보안 개선 사항 (선택)

### 1. Pre-commit Hook 설정
```bash
# pre-commit 설치
uv add --dev pre-commit

# .pre-commit-config.yaml 생성
cat > .pre-commit-config.yaml << 'EOF'
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.5.0
    hooks:
      - id: check-added-large-files
      - id: check-yaml
      - id: end-of-file-fixer
      - id: trailing-whitespace
  
  - repo: https://github.com/Yelp/detect-secrets
    rev: v1.4.0
    hooks:
      - id: detect-secrets
        args: ['--baseline', '.secrets.baseline']
EOF

# Hook 설치
pre-commit install
```

### 2. Secret Scanning
```bash
# Gitleaks로 시크릿 스캔
brew install gitleaks
gitleaks detect --source . --verbose
```

### 3. 의존성 보안 스캔
```bash
# Safety로 의존성 취약점 확인
uv add --dev safety
uv run safety check
```

## 🚨 보안 인시던트 대응

### API 키가 노출된 경우:
1. **즉시** 노출된 API 키를 무효화 (OpenAI/Firecrawl 대시보드)
2. 새로운 API 키 생성 및 `.env` 파일 업데이트
3. Git 히스토리에서 키 제거 (위의 명령어 참조)
4. 노출 기간 동안의 사용량 및 비정상적인 활동 확인

### 문의처:
- 보안 이슈 발견 시: 프로젝트 관리자에게 직접 연락
- OpenAI 보안: https://platform.openai.com/docs/guides/safety-best-practices

---

**마지막 업데이트**: 2025-10-28
**담당자**: Security Team

