"""
config 프로젝트의 URL 설정.

urlpatterns 리스트는 URL을 뷰와 연결합니다.
자세한 내용: https://docs.djangoproject.com/ko/4.2/topics/http/urls/

예시:
함수형 뷰
    1. import 추가:  from my_app import views
    2. URL 추가:     path('', views.home, name='home')
클래스형 뷰
    1. import 추가:  from other_app.views import Home
    2. URL 추가:     path('', Home.as_view(), name='home')
다른 URLconf 포함
    1. include() 함수 import: from django.urls import include, path
    2. URL 추가:              path('blog/', include('blog.urls'))
"""

from django.contrib import admin        # Django 기본 관리자 사이트
from django.urls import path, include   # URL 패턴 정의와 다른 URLconf 포함

urlpatterns = [
    path('admin/', admin.site.urls),                    # /admin/ 요청 → 관리자 사이트로 라우팅
    path('api/content/',include("apps.content.urls"))   # /api/content/ 요청 → content 앱의 urls.py로 위임
]

# 전역 404 에러 발생 시 사용할 커스텀 핸들러 지정
handler404 = "apps.common.exception.custom_exception_handler.custom_404_handler"