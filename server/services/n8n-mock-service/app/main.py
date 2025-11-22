from fastapi import FastAPI
from contextlib import asynccontextmanager
import subprocess
import httpx
import asyncio
import os

# Global variable to store n8n process
n8n_process = None

async def start_n8n():
    """Start n8n in background"""
    global n8n_process
    env = os.environ.copy()
    env["N8N_PORT"] = "5678"
    env["N8N_PROTOCOL"] = "http"
    env["N8N_HOST"] = "0.0.0.0"
    env["N8N_BASIC_AUTH_ACTIVE"] = "false"
    env["N8N_DIAGNOSTICS_ENABLED"] = "false"
    env["N8N_LOG_LEVEL"] = "warn"
    
    n8n_process = subprocess.Popen(
        ["n8n", "start"],
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    
    # Wait for n8n to be ready
    max_retries = 60
    for i in range(max_retries):
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get("http://localhost:5678/healthz", timeout=2.0)
                if response.status_code == 200:
                    print("n8n is ready!")
                    return True
        except:
            pass
        await asyncio.sleep(2)
    
    print("n8n failed to start")
    return False

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage n8n lifecycle - startup and shutdown"""
    # Startup: Start n8n
    await start_n8n()
    yield
    # Shutdown: Stop n8n
    global n8n_process
    if n8n_process:
        n8n_process.terminate()
        n8n_process.wait()

app = FastAPI(lifespan=lifespan)

@app.get("/health")
async def health():
    """Check if n8n is running and responding"""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get("http://localhost:5678/healthz", timeout=2.0)
            if response.status_code == 200:
                return {
                    "status": "n8n-mock-service ok",
                    "n8n_status": "connected",
                    "n8n_healthy": True
                }
    except Exception as e:
        return {
            "status": "n8n-mock-service ok",
            "n8n_status": "disconnected",
            "n8n_healthy": False,
            "error": str(e)
        }
    
    return {
        "status": "n8n-mock-service ok",
        "n8n_status": "unknown",
        "n8n_healthy": False
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
