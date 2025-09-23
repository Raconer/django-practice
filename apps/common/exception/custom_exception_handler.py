from django.http import JsonResponse # Django 기본 JSON 응답 클래스
from typing import Any # 타입 힌트용 Any
from rest_framework.views import exception_handler # DRF 기본 예외 처리기
from rest_framework.response import Response # DRF Response 객체

# Django 전역 404 에러 핸들러
def custom_404_handler(request, exception):
  return JsonResponse(
      {
          "error": {"code": "not_found", "message": "요청하신 리소스를 찾을 수 없습니다."},
          "path": request.path,
      },
      status=404,
  )
  
# 예외 상황별 Response 매핑 클래스
class ExceptionMapper:
  
  @staticmethod  # 잘못된 요청 (Bad Request)
  def handle_400(exception: Exception, path: str) -> Response:
    return Response(
        {"error": str(exception), "path": path, "status": 400},
        status=400,
    )

  @staticmethod  # 권한 없음 (Forbidden)
  def handle_403(exception: Exception, path: str) -> Response:
    return Response(
        {"error": "Forbidden", "path": path, "status": 403},
        status=403,
    )

  @staticmethod # 리소스를 찾을 수 없음 (Not Found)
  def handle_404(exception: Exception, path: str) -> Response:
    return Response(
        {"error": "Not Found", "path": path, "status": 404},
        status=404,
    )

  @staticmethod # 내부 서버 오류 (Internal Server Error)
  def handle_500(exception: Exception, path: str) -> Response:
    return Response(
        {"error": "Internal Server Error", "path": path, "status": 500},
        status=500,
    )

# Django REST Framework 전역 예외 처리기
def custom_exception_handler(exception: Exception, context: dict[str, Any]) -> Response:
  # DRF 기본 예외 처리기로 먼저 위임
  response: Response | None = exception_handler(exception, context)
  path: str = context["request"].path

  if response is not None:
      code: int = response.status_code
      # 상태 코드별 맞춤 핸들러 호출
      if code == 400:
          return ExceptionMapper.handle_400(exception, path)
      elif code == 403:
          return ExceptionMapper.handle_403(exception, path)
      elif code == 404:
          return ExceptionMapper.handle_404(exception, path)
      else:
          return ExceptionMapper.handle_500(exception, path)

  # DRF가 모르는 예외 → 무조건 500
  return ExceptionMapper.handle_500(exception, path)
