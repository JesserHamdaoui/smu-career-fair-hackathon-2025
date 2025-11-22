from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import httpx

app = FastAPI(title="API Gateway")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],  # Frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Service URLs
AUTH_SERVICE_URL = "http://auth-service:8001"
N8N_SERVICE_URL = "http://n8n-mock-service:8003"
PYTHON_SERVICE_URL = "http://python-mock-service:8002"

@app.get("/health")
def health():
    return {"status": "gateway ok"}

# Auth service routes
@app.api_route("/api/auth/{path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def proxy_auth(path: str, request: Request):
    """Proxy requests to auth service"""
    async with httpx.AsyncClient() as client:
        url = f"{AUTH_SERVICE_URL}/{path}"
        
        # Get request body
        body = await request.body()
        
        # Forward the request
        response = await client.request(
            method=request.method,
            url=url,
            content=body,
            headers=dict(request.headers),
            params=dict(request.query_params)
        )
        
        return response.json()

# N8N service routes
@app.api_route("/api/n8n/{path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def proxy_n8n(path: str, request: Request):
    """Proxy requests to n8n service"""
    async with httpx.AsyncClient() as client:
        url = f"{N8N_SERVICE_URL}/{path}"
        body = await request.body()
        
        response = await client.request(
            method=request.method,
            url=url,
            content=body,
            headers=dict(request.headers),
            params=dict(request.query_params)
        )
        
        return response.json()

# Python service routes
@app.api_route("/api/python/{path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def proxy_python(path: str, request: Request):
    """Proxy requests to python service"""
    async with httpx.AsyncClient() as client:
        url = f"{PYTHON_SERVICE_URL}/{path}"
        body = await request.body()
        
        response = await client.request(
            method=request.method,
            url=url,
            content=body,
            headers=dict(request.headers),
            params=dict(request.query_params)
        )
        
        return response.json()
