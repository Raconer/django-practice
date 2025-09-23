"""
config 프로젝트의 WSGI 설정 파일.

WSGI callable을 모듈 수준 변수 ``application``으로 노출합니다.

자세한 내용은 아래 문서를 참고하세요:
https://docs.djangoproject.com/ko/4.2/howto/deployment/wsgi/
"""

import os
from django.core.wsgi import get_wsgi_application

# Django 설정 모듈을 기본값으로 지정 (config/settings.py)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# WSGI 애플리케이션 객체 생성 (동기 웹 서버에서 사용)
application = get_wsgi_application()
