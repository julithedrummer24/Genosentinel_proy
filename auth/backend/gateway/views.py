import requests
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import AccessToken

# Define tus servicios
SERVICES = {
    "clinica": "http://clinica_service:3000",
    "genomica": "http://genoma_service:8002/api/genoma",
}


def get_user_from_auth_header(auth_header):
    if not auth_header or not auth_header.startswith("Bearer "):
        raise ValueError("Missing or invalid Authorization header")

    token_str = auth_header.split(" ", 1)[1].strip()

    # Decodificar token con SimpleJWT
    token = AccessToken(token_str)
    user_id = token.get("user_id")

    if not user_id:
        raise ValueError("user_id not found in token")

    User = get_user_model()
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        raise ValueError("User not found")

    return user


def require_admin(view_func):
    def wrapper(request, *args, **kwargs):
        auth_header = request.headers.get("Authorization")

        try:
            user = get_user_from_auth_header(auth_header)
        except Exception as e:
            print(f"[AUTH] Token inválido: {e}")
            return JsonResponse({"error": "Unauthorized"}, status=401)

        user_role = (getattr(user, "role", "") or "").upper()
        is_admin = user.is_staff or user.is_superuser or user_role == "ADMIN"

        if not is_admin:
            return JsonResponse(
                {"error": "Forbidden: ADMIN SUGERIDO"},
                status=403,
            )

        request.user = user
        return view_func(request, *args, **kwargs)

    return wrapper


def proxy_to_service(request, service_name, path):
    if service_name not in SERVICES:
        return JsonResponse({"error": "Invalid service"}, status=400)

    base_url = SERVICES[service_name]
    target_url = (
        f"{base_url.rstrip('/')}/{path.lstrip('/')}"
        if path.strip("/")
        else base_url
    )

    headers = {
        "Authorization": request.headers.get("Authorization"),
        "Content-Type": request.content_type or "application/json",
    }

    try:
        resp = requests.request(
            method=request.method,
            url=target_url,
            headers=headers,
            data=request.body or None,
            params=request.GET,
            timeout=15,
        )
    except requests.exceptions.RequestException as e:
        print(f"Proxy error to {service_name}: {e}")
        return JsonResponse(
            {"error": f"{service_name.title()} service unavailable"},
            status=503,
        )

    content_type = (resp.headers.get("content-type") or "").lower()
    text_body = resp.text or ""

    # DEBUG opcional (puede ayudarte a ver qué llega del MS):
    print(
        f"[GATEWAY {service_name}] {request.method} {target_url} -> "
        f"{resp.status_code}, body='{text_body[:200]}'"
    )

    # 1) Si el cuerpo viene vacío (ej: 204 No Content)
    if not text_body.strip():
        return JsonResponse({}, status=resp.status_code, safe=False)

    # 2) Si parece JSON, intentamos parsear
    if content_type.startswith("application/json"):
        try:
            data = resp.json()
            return JsonResponse(data, status=resp.status_code, safe=False)
        except ValueError as e:
            print(f"[GATEWAY] Error parseando JSON desde {service_name}: {e}")
            return JsonResponse(
                {"raw_response": text_body},
                status=resp.status_code,
            )

    # 3) Cualquier otro tipo de respuesta → raw
    return JsonResponse({"raw_response": text_body}, status=resp.status_code)


@csrf_exempt
@require_admin
def proxy_clinica(request, path=""):
    return proxy_to_service(request, "clinica", path)


@csrf_exempt
@require_admin
def proxy_genomica(request, path=""):
    return proxy_to_service(request, "genomica", path)
