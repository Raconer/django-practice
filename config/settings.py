"""
Django 설정 (config 프로젝트용)

이 파일은 django-admin startproject 명령어로 생성되었습니다. (Django 4.2.24 버전 사용)

이 파일에 대한 자세한 내용은 아래 문서를 참고하세요:
https://docs.djangoproject.com/ko/4.2/topics/settings/

설정 항목과 그 값들의 전체 목록은 아래 문서를 참고하세요:
https://docs.djangoproject.com/ko/4.2/ref/settings/
"""
# 경로 처리를 위한 Path 클래스 불러오기
from pathlib import Path 

# settings.py 기준으로 프로젝트 최상위 경로 설정
BASE_DIR = Path(__file__).resolve().parent.parent

# 기본설정은 개발용이며 운영환경에는 부적합 합니다.
# See https://docs.djangoproject.com/en/4.2/howto/deployment/checklist/

# 보안 경고: 운영 환경에서 사용하는 SECRET_KEY는 절대 노출되지 않도록 관리하세요!
SECRET_KEY = 'django-insecure-jma&umh9b_oc6^lc_wyi7wps=_7ka992gn+5$vltz2hm%goh%('

# 보안 경고: 운영 환경에서는 DEBUG 모드를 절대 켜지 마세요!
DEBUG = False

# Django가 허용할 호스트/도메인 목록
# 운영 환경에서는 서비스 도메인(예: 'example.com')을 반드시 등록해야 함
ALLOWED_HOSTS = ['localhost', '127.0.0.1']

# 프로젝트에서 사용할 Django 앱 목록
# 기본 제공 앱: admin(관리자), auth(인증/권한), contenttypes(모델 타입 관리),
# sessions(세션 관리), messages(알림 메시지), staticfiles(정적 파일 관리)
# 추가 앱: rest_framework(Django REST Framework)
INSTALLED_APPS = [
    'django.contrib.admin',         # 관리자 사이트
    'django.contrib.auth',          # 사용자 인증 및 권한
    'django.contrib.contenttypes',  # 모델의 콘텐츠 타입 관리
    'django.contrib.sessions',      # 세션 관리
    'django.contrib.messages',      # 메시지 프레임워크
    'django.contrib.staticfiles',   # 정적 파일 관리 (CSS, JS 등)
    'rest_framework',               # Django REST Framework (API 개발용)
]

# Django REST Framework 설정
# https://www.django-rest-framework.org/api-guide/settings/
REST_FRAMEWORK = {
    # 모든 예외를 apps/common/exception.py 안의 custom_exception_handler 함수로 처리하도록 지정
    "EXCEPTION_HANDLER": "apps.common.exception.custom_exception_handler"
}

# 실행 순서: 위→아래(요청), 아래→위(응답)
# 순서 규칙 요약: Security(상단) → Session → CSRF → Authentication → Messages → (기타 하단)
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',            # 보안 헤더/HTTPS 리다이렉트
    'django.contrib.sessions.middleware.SessionMiddleware',     # 세션 관리 (인증보다 먼저)
    'django.middleware.common.CommonMiddleware',                # 공통 기능 (URL 정규화 등)
    'django.middleware.csrf.CsrfViewMiddleware',                # CSRF 방어 (인증 전에 실행)
    'django.contrib.auth.middleware.AuthenticationMiddleware',  # 인증 처리 (세션 이후)
    'django.contrib.messages.middleware.MessageMiddleware',     # 메시지 전달 (알림 등)
    'django.middleware.clickjacking.XFrameOptionsMiddleware',   # 클릭재킹 방지
]

# 프로젝트의 URL 설정 모듈 지정 (최상위 URL 라우팅 담당)
ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        # Django 기본 템플릿 엔진 사용
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # 템플릿 파일을 찾을 추가 경로 (예: 'templates/' 경로 직접 지정)
        'DIRS': [],
        # 각 앱 내부의 templates/ 폴더 자동 탐색 여부
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [ # 템플릿 렌더링 시 자동으로 추가되는 컨텍스트(변수) 설정
                'django.template.context_processors.debug',             # 디버그 정보
                'django.template.context_processors.request',           # request 객체 사용 가능
                'django.contrib.auth.context_processors.auth',          # 사용자 인증 정보
                'django.contrib.messages.context_processors.messages',  # 메시지 프레임워크
            ],
        },
    },
]

# WSGI(Web Server Gateway Interface) 설정
# 배포 시 WSGI 서버(gunicorn, uwsgi 등)가 Django 애플리케이션을 찾을 경로 지정
WSGI_APPLICATION = 'config.wsgi.application'


# Database
# https://docs.djangoproject.com/en/4.2/ref/settings/#databases
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# 비밀번호 검증기 설정 (회원가입/비번 변경 시 유효성 검사)
# https://docs.djangoproject.com/en/4.2/ref/settings/#auth-password-validators
AUTH_PASSWORD_VALIDATORS = [
    {
        # 사용자 속성과 비슷한 비밀번호 방지 (ex. username 포함 등)
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        # 최소 길이 제한 (기본 8자 이상)
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        # 흔히 쓰이는 비밀번호 금지 (ex. 'password', '123456')
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        # 숫자만으로 된 비밀번호 금지
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization (다국어/시간대 설정)
# https://docs.djangoproject.com/en/4.2/topics/i18n/
LANGUAGE_CODE = 'ko-kr' # 기본 언어 (한국어)
TIME_ZONE = 'UTC'       # 기본 시간대 (협정 세계시, 배포 시 지역에 맞게 변경 가능)
USE_I18N = True         # 국제화(i18n) 지원 활성화 (다국어 번역 기능)
USE_TZ = True           # 타임존 지원 활성화 (DB 저장은 UTC, 표시 시 지역 시간 변환)


# 정적 파일 설정 (CSS, JavaScript, 이미지 등)
# https://docs.djangoproject.com/en/4.2/howto/static-files/
STATIC_URL = 'static/'

# 기본 Primary Key 필드 타입 설정
# https://docs.djangoproject.com/en/4.2/ref/settings/#default-auto-field
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'  # 기본 PK를 BigAutoField(64비트 정수)로 생성
