# Python Mock Service

FastAPI microservice template.

**Port:** 8002

## Test

```bash
curl http://localhost:8002/health
# Returns: {"status": "python-mock-service ok"}
```

## Copy This Service

```bash
cp -r services/python-mock-service services/my-service
cd services/my-service
```

**Update these files:**

1. `environment.yml` → Change `name: my-service-env`
2. `Dockerfile` → Update env name and port (`EXPOSE 8004`)
3. `Dockerfile` → Update CMD port (`--port 8004`)
4. `docker-compose.yml` → Add new service entry

## Add Endpoints

Edit `app/main.py`:

```python
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    price: float

@app.post("/items")
async def create_item(item: Item):
    return {"id": 1, **item.dict()}

@app.get("/health")
def health():
    return {"status": "ok"}
```

**Add to docker-compose.yml:**

```yaml
my-service:
  build: ./services/my-service
  container_name: my-service
  ports:
    - "8004:8004"
  environment:
    - DATABASE_URL=postgresql://user:pass@db:5432/mydb
  restart: always
```

## Examples

**REST API:**

```python
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    price: float

@app.post("/items")
async def create_item(item: Item):
    return {"id": 1, **item.dict()}
```

**External API:**

```python
import httpx

@app.get("/weather/{city}")
async def get_weather(city: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(f"https://api.weather.com/{city}")
    return response.json()
```

**Background Tasks:**

```python
from fastapi import BackgroundTasks

@app.post("/process")
async def process(data: dict, bg: BackgroundTasks):
    bg.add_task(heavy_task, data)
    return {"message": "Processing"}
```

## Add Dependencies

Edit `environment.yml`:

```yaml
dependencies:
  - sqlalchemy # Database
  - redis-py # Redis
  - boto3 # AWS
```

## Environment Variables

In `docker-compose.yml`:

```yaml
environment:
  - DATABASE_URL=postgresql://user:pass@db/mydb
  - API_KEY=secret
```

In code:

```python
import os
DATABASE_URL = os.getenv("DATABASE_URL")
```

## Debugging

```bash
docker compose logs -f python-mock-service
docker exec -it python-mock-service bash
```
