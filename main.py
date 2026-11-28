from werkzeug.middleware.dispatcher
import DispatcherMiddleware
from werkzeug.wrappers import Response

from proxy import app as proxy_app
from contacts import app as contacts_app

application = DispatcherMiddleware(
    proxy_app,
    {
         "/internal": contacts_app
     }
)
