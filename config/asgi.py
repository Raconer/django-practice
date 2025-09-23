"""
config 프로젝트의 ASGI 설정 파일.

ASGI callable을 모듈 수준 변수 "application" 으로 노출합니다.

자세한 내용은 아래 문서를 참고하세요:
https://docs.djangoproject.com/ko/4.2/howto/deployment/asgi/
"""

import os
from django.core.asgi import get_asgi_application

# Django 설정 모듈을 기본값으로 지정 (config/settings.py)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# ASGI 애플리케이션 객체 생성 (비동기 서버에서 사용)
application = get_asgi_application()
