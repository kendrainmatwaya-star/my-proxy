try:
    from werkzeuge.middle.dispatcher import DispatcherMiddleware
except ImportError:
    from werkzeug.wsgi import DispatcherMiddleware
from werkzeug.wrappers import Response

from proxy import app as proxy_app
from contacts import app as contacts_app

application = DispatcherMiddleware(
    Response("Not Found", status=404),
    {
         "/proxy": proxy_app,
        "/contacts": contacts_app,
     },
)
