# URL 패턴을 정의하기 위한 함수
from django.urls import path
# 현재 앱의 views.py에서 content_view 가져오기
from .views import content_view

urlpatterns = [
    # 루트 경로("") 요청 시 content_view 실행, 이름은 "detail"
    path("", content_view, name="detail"),
]
