import azure.functions as func

from main import app as fastapi_app

# FastAPI を、関数アプリの入口に載せる（URL は /api/health など、FastAPI の書いたまま）
app = func.AsgiFunctionApp(app=fastapi_app, http_auth_level=func.AuthLevel.ANONYMOUS)
