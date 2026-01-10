
from pydantic import BaseModel, Field
from typing import List, Optional


class SearchRequest(BaseModel):
  
    query: str = Field(
        ..., 
        description="text a chercher"
    )
    top_k: int = Field(
        default=5, 
        ge=1, 
        le=20, 
        description="Combien de résultats on veut 1-20"
    )


class SearchResult(BaseModel):
  
    item_description: str
    
    part_description: Optional[str] = None
    
    brand: Optional[str] = None
    
    model: Optional[str] = None
    
    current_stock_level: Optional[int] = None
    
    unit_price: Optional[float] = None
    
    search_score: float
    
    search_type: str
    
    confidence: str


class SearchResponse(BaseModel):

    query: str
    
    total_results: int
    
    results: List[SearchResult]
    
    message: str


class HealthResponse(BaseModel):
  
    status: str
    message: str


class StatsResponse(BaseModel):
    total_items: int
    
    index_type: str
    
    embedding_model: str
    
    similarity_threshold: float