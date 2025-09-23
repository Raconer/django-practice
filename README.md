# Django Practice Project

## 📂 프로젝트 구조

```bash
./
├── config
│   ├── init.py       # 패키지 초기화
│   ├── asgi.py           # ASGI 서버 진입점 (비동기 지원)
│   ├── settings.py       # Django 설정 파일
│   ├── urls.py           # URL 라우팅 설정
│   └── wsgi.py           # WSGI 서버 진입점 (배포용)
├── db.sqlite3            # SQLite 데이터베이스 (자동 생성)
├── manage.py             # Django 관리 스크립트
└── README.md             # 프로젝트 설명 문서
```

---

## ⚙️ 개발 환경 설정

### 1. 가상환경 생성 및 활성화

```bash
python3 -m venv .venv
source .venv/bin/activate

2. 필수 라이브러리 설치

python -m pip install --upgrade pip
python -m pip install django

3. Django 프로젝트 실행

python manage.py runserver

→ http://127.0.0.1:8000 에서 확인

⸻

📌 추가적으로 할 일
	•	.gitignore 작성
.venv/, __pycache__/, db.sqlite3 등 불필요 파일 제외
	•	앱 생성

python manage.py startapp myapp

→ 기능별로 앱을 분리해서 관리

	•	settings.py 분리
	•	settings_dev.py, settings_prod.py로 환경별 관리 권장
	•	환경 변수 관리
	•	SECRET_KEY, DEBUG, DB 접속 정보 등은 .env에 분리
	•	python-dotenv 활용 가능
	•	requirements.txt 생성

python -m pip freeze > requirements.txt
	•	첫 View & URL 연결
	•	views.py에 함수/클래스 작성 후 urls.py에 연결
	•	템플릿/정적 파일 구조 준비

templates/
static/



⸻

✅ 정리

이 프로젝트는 Django 기본 구조로, 현재는 학습용이므로 SQLite를 그대로 사용해도 무방합니다.
실무나 배포 환경으로 확장하려면 환경 변수 관리, DB 교체, 앱 모듈화 등이 추가로 필요합니다.

---
```
