#!/usr/bin/env python
"""Django의 명령줄 유틸리티 (manage.py 역할)."""
import os
import sys


def main():
    """Django 관리 명령 실행 진입점."""
    # Django 설정 모듈을 기본값으로 지정 (config/settings.py)
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    try:
        # Django의 명령 실행 함수 불러오기
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # Django가 설치되지 않았거나 환경 문제가 있을 때 에러 발생
        raise ImportError(
            """
            Django를 가져올 수 없습니다. Django가 설치되어 있고
            PYTHONPATH 환경 변수에서 사용할 수 있는지 확인했나요?
            혹시 가상환경을 활성화하는 것을 잊으셨나요?
            """
        ) from exc
    # 명령줄 인자(sys.argv)에 따라 Django 명령 실행
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    # 스크립트가 직접 실행될 때 main() 호출
    main()
