# 특정 HTTP 메소드만 허용하는 데코레이터
from django.views.decorators.http import require_http_methods
# JSON 형태의 응답을 반환하는 클래스
from django.http import JsonResponse

# 이 뷰는 GET 요청만 허용
@require_http_methods(["GET"])
def content_view(request):
  # 단순히 {"data": "SUCCESS"} 라는 JSON 응답을 반환
  return JsonResponse({"data" : "SUCCESS"});