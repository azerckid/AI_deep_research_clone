# Deep Research Clone

AI 기반 웹 리서치 및 리포트 생성 시스템

## 🚀 Features

- **AI 멀티 에이전트 시스템**: 리서치 플래너, 리서처, 분석가, 품질 검토자가 협력하여 작업
- **웹 크롤링**: Firecrawl API를 사용한 고품질 웹 컨텐츠 수집
- **자동 리포트 생성**: 수집된 정보를 바탕으로 구조화된 마크다운 리포트 생성
- **대화형 인터페이스**: Jupyter Notebook을 통한 사용자 친화적 인터페이스

## 📋 Requirements

- Python 3.13 이상
- uv (Python 패키지 관리자)
- OpenAI API 키
- Firecrawl API 키

## 🔧 Installation

1. 저장소 클론:
```bash
git clone <repository-url>
cd DEEP-RESEARCH-CLONE
```

2. 의존성 설치:
```bash
uv sync
```

3. 환경 변수 설정:
```bash
# .env.example을 복사하여 .env 생성
cp .env.example .env

# .env 파일에 API 키 입력
# OPENAI_API_KEY=your_key_here
# FIRECRAWL_API_KEY=your_key_here
```

## 🎯 Usage

### Jupyter Notebook으로 실행

1. Jupyter 실행:
```bash
uv run jupyter notebook
```

2. `deep-research-team.ipynb` 또는 `email-optimizer-team.ipynb` 열기

3. 셀을 순차적으로 실행하여 AI 에이전트 팀 초기화 및 작업 실행

### Python 스크립트로 실행

```bash
uv run python main.py
```

## 🏗️ Project Structure

```
DEEP-RESEARCH-CLONE/
├── deep-research-team.ipynb    # 리서치 팀 노트북
├── email-optimizer-team.ipynb  # 이메일 최적화 팀 노트북
├── tools.py                    # 유틸리티 함수 (웹 검색, 파일 저장)
├── main.py                     # 메인 스크립트
├── pyproject.toml              # 프로젝트 설정 및 의존성
├── .env                        # 환경 변수 (Git 추적 안 됨)
├── .env.example                # 환경 변수 템플릿
└── SECURITY.md                 # 보안 가이드
```

## 🔐 Security

이 프로젝트는 API 키와 민감한 정보를 안전하게 관리합니다:

- ✅ API 키는 환경 변수로 관리
- ✅ 입력 검증 및 보안 강화
- ✅ 파일 경로 조작 방지
- ✅ 안전한 에러 처리

자세한 내용은 [SECURITY.md](SECURITY.md)를 참조하세요.

**⚠️ 주의사항:**
- `.env` 파일을 절대 Git에 커밋하지 마세요
- API 키를 코드에 직접 하드코딩하지 마세요
- 공개 저장소에 업로드하기 전에 민감한 정보를 확인하세요

## 🛠️ Development

### 의존성 추가:
```bash
uv add <package-name>
```

### 개발 의존성 추가:
```bash
uv add --dev <package-name>
```

### 코드 품질 검사:
```bash
# Linting
uv run ruff check .

# Formatting
uv run ruff format .
```

## 📚 Dependencies

주요 의존성:
- `autogen` - AI 에이전트 프레임워크
- `autogen-agentchat` - 멀티 에이전트 채팅
- `autogen-ext[openai]` - OpenAI 통합
- `firecrawl-py` - 웹 크롤링
- `python-dotenv` - 환경 변수 관리

전체 의존성 목록은 `pyproject.toml`을 참조하세요.

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Troubleshooting

### API Rate Limit 오류
```
RuntimeError: RateLimitError: Error code: 429
```
**해결책**: 잠시 기다렸다가 재시도하거나, 다른 모델로 변경 (`gpt-4o-mini` 권장)

### API 키 오류
```
Error: API key not configured
```
**해결책**: `.env` 파일에 올바른 API 키가 설정되어 있는지 확인

### 패키지 설치 오류
```
Package not found
```
**해결책**: `uv sync` 명령어로 모든 의존성 재설치

## 📞 Contact

문제가 발생하거나 질문이 있으시면 이슈를 생성해 주세요.

---

**Built with ❤️ using Python 3.13+ and AI**

