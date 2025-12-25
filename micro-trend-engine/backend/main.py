from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from elasticsearch import Elasticsearch
from motor.motor_asyncio import AsyncIOMotorClient
import json
from typing import List, Dict
from fastapi.responses import JSONResponse
import asyncio
from fastapi import WebSocket
import uvicorn
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'nlp'))
from nlp_utils import expand_domain_keywords

app = FastAPI(title="Micro-Trend Detection API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Elasticsearch client
es = Elasticsearch(['http://localhost:9200'])

# MongoDB client
mongo_client = AsyncIOMotorClient('mongodb://localhost:27017')
db = mongo_client.micro_trends

@app.get("/trends/latest")
async def get_latest_trends(limit: int = 10):
    """Get latest trends from Elasticsearch."""
    try:
        response = es.search(
            index="trends",
            body={
                "size": limit,
                "sort": [{"timestamp": {"order": "desc"}}],
                "query": {"match_all": {}}
            }
        )
        trends = [hit["_source"] for hit in response["hits"]["hits"]]
        return {"trends": trends}
    except Exception as e:
        if "index_not_found_exception" in str(e).lower():
            return {"trends": []}
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/trends/top")
async def get_top_trends(limit: int = 10):
    """Get top trending keywords."""
    try:
        # Aggregate keywords
        response = es.search(
            index="trends",
            body={
                "size": 0,
                "aggs": {
                    "top_keywords": {
                        "terms": {"field": "keywords", "size": limit}
                    }
                }
            }
        )
        top_keywords = response["aggregations"]["top_keywords"]["buckets"]
        return {"top_keywords": top_keywords}
    except Exception as e:
        if "index_not_found_exception" in str(e).lower():
            return {"top_keywords": []}
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/trends/sentiment")
async def get_sentiment_analysis():
    """Get sentiment distribution."""
    try:
        response = es.search(
            index="trends",
            body={
                "size": 0,
                "aggs": {
                    "sentiment_ranges": {
                        "range": {
                            "field": "sentiment",
                            "ranges": [
                                {"to": -0.5, "key": "negative"},
                                {"from": -0.5, "to": 0.5, "key": "neutral"},
                                {"from": 0.5, "key": "positive"}
                            ]
                        }
                    }
                }
            }
        )
        sentiment = response["aggregations"]["sentiment_ranges"]["buckets"]
        return {"sentiment": sentiment}
    except Exception as e:
        if "index_not_found_exception" in str(e).lower():
            return {"sentiment": []}
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/trends/search")
async def search_trends(keyword: str, limit: int = 10):
    """Search trends by keyword."""
    try:
        response = es.search(
            index="trends",
            body={
                "size": limit,
                "query": {
                    "match": {"keywords": keyword}
                },
                "sort": [{"timestamp": {"order": "desc"}}]
            }
        )
        trends = [hit["_source"] for hit in response["hits"]["hits"]]
        return {"trends": trends}
    except Exception as e:
        if "index_not_found_exception" in str(e).lower():
            return {"trends": []}
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/search/domain")
async def search_domain(query: str, limit: int = 20):
    """Search trends by domain with keyword expansion."""
    try:
        expanded_keywords = expand_domain_keywords(query)
        
        # Create a query that matches any of the expanded keywords
        should_clauses = [{"match": {"keywords": kw}} for kw in expanded_keywords]
        
        response = es.search(
            index="trends",
            body={
                "size": limit,
                "query": {
                    "bool": {
                        "should": should_clauses,
                        "minimum_should_match": 1
                    }
                },
                "sort": [{"timestamp": {"order": "desc"}}]
            }
        )
        trends = [hit["_source"] for hit in response["hits"]["hits"]]
        return {"trends": trends, "expanded_keywords": expanded_keywords}
    except Exception as e:
        if "index_not_found_exception" in str(e).lower():
            return {"trends": [], "expanded_keywords": expand_domain_keywords(query)}
        raise HTTPException(status_code=500, detail=str(e))

@app.websocket("/ws/trends")
async def websocket_trends(websocket: WebSocket):
    """WebSocket endpoint for real-time trend updates."""
    await websocket.accept()
    try:
        while True:
            # Send latest trends every 5 seconds
            await asyncio.sleep(5)
            try:
                response = es.search(
                    index="trends",
                    body={
                        "size": 5,
                        "sort": [{"timestamp": {"order": "desc"}}],
                        "query": {"match_all": {}}
                    }
                )
                trends = [hit["_source"] for hit in response["hits"]["hits"]]
                await websocket.send_json({"type": "latest_trends", "data": trends})
            except Exception as e:
                if "index_not_found_exception" not in str(e).lower():
                    await websocket.send_json({"type": "error", "message": str(e)})
    except Exception as e:
        print(f"WebSocket error: {e}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)