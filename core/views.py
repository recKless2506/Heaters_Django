import asyncio
import json
import random

import httpx
from django.conf import settings
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.csrf import csrf_exempt


@method_decorator(csrf_exempt, name="dispatch")
class ProcessRequestView(View):
    """
    Простой асинхронный сервис:
    - принимает ID заявки
    - ждёт 5–10 секунд
    - вычисляет "результат"
    - отправляет его обратно в основной сервис по HTTP.
    """

    async def post(self, request, *args, **kwargs):
        try:
            payload = json.loads(request.body.decode("utf-8"))
            request_id = int(payload.get("request_id"))
        except (ValueError, TypeError, json.JSONDecodeError):
            return JsonResponse(
                {"success": False, "message": "Некорректное тело запроса"},
                status=400,
            )

        # Отложенное действие: ждём 5–10 секунд
        delay = random.randint(5, 10)
        await asyncio.sleep(delay)

        # Простейший "случайный" результат — например, коэффициент эффективности
        result_value = round(random.uniform(0.5, 1.5), 3)

        # Отправляем результат обратно в основной Go‑сервис
        async with httpx.AsyncClient() as client:
            try:
                await client.put(
                    f"{settings.GO_SERVICE_BASE_URL}/heaters_application/{request_id}/result",
                    json={
                        "token": settings.ASYNC_RESULT_TOKEN,
                        "result": result_value,
                    },
                    timeout=15.0,
                )
            except Exception:
                # Для учебного примера можно просто вернуть ошибку
                return JsonResponse(
                    {
                        "success": False,
                        "message": "Не удалось отправить результат в основной сервис",
                    },
                    status=502,
                )

        return JsonResponse(
            {
                "success": True,
                "message": "Отложенное действие выполнено",
                "request_id": request_id,
                "result": result_value,
                "delay_seconds": delay,
            }
        )


