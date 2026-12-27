"""
ASGI entry point: the app and its API, the CalDAV server, and the WebSocket for live updates.

uvicorn serves it: in development with --reload (`just dev-backend`), in production behind nginx
(docker/supervisord.conf).
"""

import os
from typing import cast

from django.contrib.staticfiles.handlers import ASGIStaticFilesHandler
from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

# Django must be set up before anything touches models.
django_application = get_asgi_application()

from a2wsgi import WSGIMiddleware  # noqa: E402
from asgiref.typing import ASGI3Application, ASGIReceiveCallable, ASGISendCallable, HTTPScope  # noqa: E402
from channels.auth import AuthMiddlewareStack  # noqa: E402
from channels.routing import ProtocolTypeRouter, URLRouter  # noqa: E402
from django.conf import settings  # noqa: E402

from apps.core.caldav.app import create_application  # noqa: E402
from apps.core.realtime.routing import websocket_urlpatterns  # noqa: E402
from apps.core.realtime.security import OriginCheck  # noqa: E402

if settings.DEBUG:
    # The Django admin's static files, as runserver would serve them; in production nginx does.
    django_application = ASGIStaticFilesHandler(django_application)

_caldav_prefix = settings.CALDAV_PATH.rstrip("/") or "/caldav"
# Radicale is a WSGI application; its requests run in a thread pool, so a slow one (e.g. the
# delay after a failed login) doesn't hold up the other requests.
_caldav_application = WSGIMiddleware(create_application(), workers=20)


async def http_application(scope: HTTPScope, receive: ASGIReceiveCallable, send: ASGISendCallable) -> None:
    """Requests under the CalDAV prefix go to Radicale, mounted there; all others to Django."""
    path = scope["path"]
    if path == _caldav_prefix or path.startswith(_caldav_prefix + "/"):
        mounted = {**scope, "root_path": scope.get("root_path", "") + _caldav_prefix}
        # a2wsgi has ASGI types of its own; these are the same messages as asgiref's.
        return await _caldav_application(mounted, receive, send)  # type: ignore[arg-type]
    return await django_application(scope, receive, send)


application = ProtocolTypeRouter(
    {
        "http": http_application,
        # Channels' stubs type its middleware as any kind of application, and its URLRouter as taking
        # patterns of their own; at runtime they are ASGI 3 applications and Django's path() patterns.
        "websocket": OriginCheck(
            cast(ASGI3Application, AuthMiddlewareStack(URLRouter(websocket_urlpatterns)))  # type: ignore[arg-type]
        ),
    }
)
