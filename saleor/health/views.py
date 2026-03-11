from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import datetime


@csrf_exempt
@require_http_methods(["GET", "HEAD"])
def health_check(request):
    """
    Endpoint de health check para keep-alive e monitoring.
    Usado por: UptimeRobot, Cron-job.org, etc.
    """
    return JsonResponse({
        "status": "healthy",
        "service": "BellaFlora API",
        "timestamp": datetime.datetime.now().isoformat(),
        "database": "connected"  # TODO: adicionar check real do DB
    })
