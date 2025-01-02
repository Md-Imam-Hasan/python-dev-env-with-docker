import debugpy
import redis
from fastapi import FastAPI

debugpy.listen(("0.0.0.0", 5678))

app = FastAPI()

r = redis.Redis(host="redis", port=6379)


@app.get("/")
async def root():
    return {"message": "Hello World123"}

@app.get("/hits")
def root():
    r.incr("hits")
    return {"number of hits": r.get("hits")}