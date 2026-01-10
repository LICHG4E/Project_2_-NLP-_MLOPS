

from fastapi import APIRouter, HTTPException

from .models import SearchRequest
from .models import SearchResponse
from .models import SearchResult
from .models import HealthResponse
from .models import StatsResponse

from .utils import calculate_confidence
from .utils import format_search_message


router = APIRouter()


retriever_instance = None


def set_retriever(retriever):
    
    global retriever_instance
    retriever_instance = retriever


@router.get("/", response_model=HealthResponse)
async def root():
    """
    URL: http://localhost:8000/
    Méthode: GET
    """
    
    response = HealthResponse(
        status="online",
        message="search Api is running successfully"
    )
    
    return response


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """    
    URL: http://localhost:8000/health
    Méthode: GET
        """
    
    if retriever_instance is None:
        raise HTTPException(
            status_code=503,
            detail="error intervent"
        )
    
    response = HealthResponse(
        status="healthy",
        message=" prêt à recevoir des requêtes"
    )
    
    return response


# @router.post("/search", response_model=SearchResponse)
# async def search_parts(request: SearchRequest):
#     """
#     URL: http://localhost:8000/search
#     Méthode: POST

#     """
    
#     if retriever_instance is None:
#         raise HTTPException(
#             status_code=503,
#             detail=" recherche nest pas disponible"
#         )
    
#     query_text = request.query
#     query_text_clean = query_text.strip()
    
#     if query_text_clean == "":
#         raise HTTPException(
#             status_code=400,
#             detail="requette est vide"
#         )
    
#     try:
#         number_of_results = request.top_k
#         raw_results = retriever_instance.search(query_text, k=number_of_results)
        
#         formatted_results_list = []
        
#         for single_result in raw_results:
            
#             item_desc = single_result.get('item_description', 'N/A')
#             part_desc = single_result.get('part_description')
#             brand_name = single_result.get('brand')
#             model_name = single_result.get('model')
#             stock_level = single_result.get('current_stock_level')
#             price = single_result.get('unit_price')
#             score = single_result['search_score']
#             search_method = single_result['search_type']
            
#             score_rounded = round(score, 4)
            
#             confidence_level = calculate_confidence(score, search_method)
            
#             result_object = SearchResult(
#                 item_description=item_desc,
#                 part_description=part_desc,
#                 brand=brand_name,
#                 model=model_name,
#                 current_stock_level=stock_level,
#                 unit_price=price,
#                 search_score=score_rounded,
#                 search_type=search_method,
#                 confidence=confidence_level
#             )
            
#             formatted_results_list.append(result_object)
        
#         if len(formatted_results_list) > 0:
#             first_confidence = formatted_results_list[0].confidence
#         else:
#             first_confidence = "Low"
        
#         response_message = format_search_message(formatted_results_list, first_confidence)
        
#         final_response = SearchResponse(
#             query=query_text,
#             total_results=len(formatted_results_list),
#             results=formatted_results_list,
#             message=response_message
#         )
        
#         return final_response
    
#     except Exception as error:
#         error_message = str(error)
#         raise HTTPException(
#             status_code=500,
#             detail=f"Erreur lors de la recherche : {error_message}"
#         )
@router.post("/search", response_model=SearchResponse)
async def search_parts(request: SearchRequest):
    """
    URL: http://localhost:8000/search
    Méthode: POST
    """
    
    if retriever_instance is None:
        raise HTTPException(
            status_code=503,
            detail="recherche n'est pas disponible"
        )
    
    query_text = request.query
    query_text_clean = query_text.strip()
    
    if query_text_clean == "":
        raise HTTPException(
            status_code=400,
            detail="requête est vide"
        )
    
    try:
        number_of_results = request.top_k
        raw_results = retriever_instance.search(query_text, k=number_of_results)
        
        formatted_results_list = []
        
        for single_result in raw_results:
            item_desc = single_result.get('item_description', 'N/A')
            part_desc = single_result.get('part_description', 'N/A')  
            brand_name = single_result.get('brand', 'N/A')  
            model_name = single_result.get('model', 'N/A')  
            stock_level = single_result.get('current_stock_level', 0)  
            
            min_price = single_result.get('minimum_price_per_nos_(rm)', 0.0)
            max_price = single_result.get('maximum_price_per_nos_(rm)', 0.0)
            price = max_price if max_price > 0 else min_price
            
            score = single_result.get('search_score', 0.0)  
            search_method = single_result.get('search_type', 'unknown')
            
            score_rounded = round(score, 4)
            
            confidence_level = calculate_confidence(score, search_method)
            
            result_object = SearchResult(
                item_description=item_desc,
                part_description=part_desc,
                brand=brand_name,
                model=model_name,
                current_stock_level=stock_level,
                unit_price=price,
                search_score=score_rounded,
                search_type=search_method,
                confidence=confidence_level
            )
            
            formatted_results_list.append(result_object)
        
        if len(formatted_results_list) > 0:
            first_confidence = formatted_results_list[0].confidence
        else:
            first_confidence = "Low"
        
        response_message = format_search_message(formatted_results_list, first_confidence)
        
        final_response = SearchResponse(
            query=query_text,
            total_results=len(formatted_results_list),
            results=formatted_results_list,
            message=response_message
        )
        
        return final_response
    
    except Exception as error:
        error_message = str(error)
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors de la recherche : {error_message}"
        )

@router.get("/stats", response_model=StatsResponse)
async def get_stats():
    """  
    URL: http://localhost:8000/stats
    Méthode: GET
    
    
    /////Informations sur l'index (nombre d'items, modèle utilisé, etc.)
    """
    
    if retriever_instance is None:
        raise HTTPException(
            status_code=503, 
            detail="Retriever non disponible"
        )
    
    try:
        metadata_list = retriever_instance.vector_store.metadata
        total_items_count = len(metadata_list)
        
        stats_response = StatsResponse(
            total_items=total_items_count,
            index_type="Hybrid (FAISS + BM25)",
            embedding_model="all-MiniLM-L6-v2",
            similarity_threshold=0.6
        )
        
        return stats_response
    
    except Exception as error:
        error_message = str(error)
        raise HTTPException(
            status_code=500, 
            detail=error_message
        )