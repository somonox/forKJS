import os
import fitz
import pymupdf4llm
import requests
from fastapi import FastAPI, Body, UploadFile, File
from pydantic import BaseModel
from starlette.requests import Request
from starlette.responses import Response, RedirectResponse, JSONResponse
from fastapi import HTTPException
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI()

@app.get("/hello")
async def hello():
    return {"message": "Hello, World!"}