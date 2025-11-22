# N8N Mock Service

FastAPI service that runs n8n workflow automation internally.

**Ports:** 8003 (API) | 5678 (n8n UI)

## Access n8n

Open http://localhost:5678 in your browser.

## Create a Workflow

1. Click `+` → Search "Webhook" → Set path to `test-webhook`
2. Add "Respond to Webhook" node
3. Click "Save" → Toggle "Active" to ON

Test it:

```bash
curl -X POST http://localhost:5678/webhook/test-webhook \
  -H "Content-Type: application/json" \
  -d '{"message": "test"}'
```

## Use in Your App

**Via Webhook:**

```python
import httpx

async with httpx.AsyncClient() as client:
    response = await client.post(
        "http://localhost:5678/webhook/your-path",
        json={"data": "value"}
    )
```

**Via API:**

```python
response = await client.post(
    f"http://localhost:5678/api/v1/workflows/{id}/execute",
    headers={"X-N8N-API-KEY": "key"}
)
```

## Health Check

```bash
curl http://localhost:8003/health  # Verifies n8n is running
```

## Copy This Service

```bash
cp -r services/n8n-mock-service services/my-n8n-service
```

**Then update:**

1. `environment.yml` → Change env name
2. `Dockerfile` → Update env name and port
3. `app/main.py` → Change port in `uvicorn.run()`
4. `docker-compose.yml` → Add new service entry

## Customize

**Change ports:** Edit `app/main.py` line `uvicorn.run(app, port=YOUR_PORT)`

**Add endpoints:** Edit `app/main.py`:

```python
@app.post("/my-endpoint")
async def my_endpoint():
    return {"result": "data"}
```

**Configure n8n:** Edit `docker-compose.yml`:

```yaml
environment:
  - N8N_BASIC_AUTH_ACTIVE=true
  - N8N_BASIC_AUTH_USER=admin
  - N8N_BASIC_AUTH_PASSWORD=secret
```
