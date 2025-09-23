from django.views.decorators.http import require_http_methods
from django.http import JsonResponse

@require_http_methods(["GET", "POST"])
def content_view():
  return JsonResponse({"data" : "SUCCESS"});