
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class MatchResult(BaseModel):
    """Single match result from semantic search"""
    equipment_name: str = Field(..., description="Name of the matched equipment")
    confidence_score: float = Field(..., ge=0.0, le=1.0, description="Confidence score between 0 and 1")
    rank: int = Field(..., description="Rank position of the match")
    explanation: str = Field(..., description="Brief explanation of the match")


class SearchRequest(BaseModel):
    """Request model for semantic search"""
    designation: str = Field(..., min_length=1, description="Equipment designation to search for")
    top_k: int = Field(default=5, ge=1, le=20, description="Number of top matches to return")


class SearchResponse(BaseModel):
    """Response model for semantic search"""
    query: str = Field(..., description="Original search query")
    matches: List[MatchResult] = Field(..., description="List of matching equipment")
    total_matches: int = Field(..., description="Total number of matches found")
    search_time_ms: float = Field(..., description="Search execution time in milliseconds")


class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    timestamp: str
    version: str



app = FastAPI(
    title="NLP Semantic Matching API",
    description="API for matching equipment designations against an official database using semantic similarity",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)



@app.get("/", tags=["Root"])
async def root():
    """Root endpoint with API information"""
    return {
        "message": "NLP Semantic Matching API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        timestamp=datetime.now().isoformat(),
        version="1.0.0"
    )


@app.post("/search", response_model=SearchResponse, tags=["Search"])
async def search_equipment(request: SearchRequest):
    mock_matches = [
        MatchResult(
            equipment_name="Bosch Industrial Screwdriver GSR 18V-50",
            confidence_score=0.95,
            rank=1,
            explanation="High semantic similarity with 'industrial screwdriver' terms"
        ),
        MatchResult(
            equipment_name="Bosch Professional Drill Driver",
            confidence_score=0.82,
            rank=2,
            explanation="Matches 'Bosch' brand and tool category"
        ),
        MatchResult(
            equipment_name="Industrial Power Tool Set",
            confidence_score=0.71,
            rank=3,
            explanation="Partial match on 'industrial' category"
        )
    ]
    
    return SearchResponse(
        query=request.designation,
        matches=mock_matches[:request.top_k],
        total_matches=len(mock_matches),
        search_time_ms=12.5
    )


@app.get("/search", response_model=SearchResponse, tags=["Search"])
async def search_equipment_get(
    designation: str = Query(..., min_length=1, description="Equipment designation to search"),
    top_k: int = Query(default=5, ge=1, le=20, description="Number of top matches")
):
    
    request = SearchRequest(designation=designation, top_k=top_k)
    return await search_equipment(request)



if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)