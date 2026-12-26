import asyncio
import time
from fastapi import FastAPI

app = FastAPI()

@app.get("/block")
async def block():
    time.sleep(2)  # freezes the server for 2 seconds
    return "done"
@app.get("/fixed")
async def fixed():
    await asyncio.sleep(2)  # waits without freezing the server
    return "done"
