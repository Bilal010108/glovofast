from authlib.integrations.starlette_client import OAuth
from fastapi import APIRouter
from starlette.requests import Request
from delivery_app.config import settings


social_auth_router = APIRouter(prefix='/oauth',tags=['Social_Auth'])

oauth = OAuth()
oauth.register(
    name ='github',
    client_id =settings.GIT_CLIENT_ID,
    client_secret =settings.GIT_KEY,
    authorize_url ='https://github.com/login/oauth/authorize/',
)


oauth.register(
    name ='google',
    client_id =settings.GOOGLE_CLIENT_ID,
    client_secret =settings.GOOGLE_KEY,
    authorize_url="https://accounts.google.com/o/oauth2/auth",
    client_kwargs={"scope": "openid profile email"},
)







@social_auth_router.get('/github/')
async def github_login(request:Request):
    redirect_uri =settings.GITHUB_LOGIN_CALLBACK
    return await oauth.github.authorize_redirect(request,redirect_uri)


@social_auth_router.get('/google/')
async def google_login(request:Request):
    redirect_uri =settings.GOOGLE_LOGIN_CALLBACK
    return await oauth.google.authorize_redirect(request,redirect_uri)

