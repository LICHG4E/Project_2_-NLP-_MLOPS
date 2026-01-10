from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sys
from pathlib import Path

parent_directory = Path(__file__).parent.parent
parent_directory_string = str(parent_directory)
sys.path.append(parent_directory_string)

from retriever import Retriever

from .routes import router
from .routes import set_retriever


def create_application():

    
    application = FastAPI(
        title="Spare Parts Search API",
        description="API de recherche sémantique en utilisant FAISS et BM25",
        version="1.0.0",
        docs_url="/docs",
        redoc_url="/redoc"
    )
    
    application.add_middleware(
        CORSMiddleware,
        allow_origins=["*"], 
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    application.include_router(router)
    
    return application


def initialize_retriever():
    
    try:
        retriever_object = Retriever()
        
        
        return retriever_object
    
    except FileNotFoundError as file_error:
        
        error_message = str(file_error)
        print(f"   {error_message}")
        
        
        return None
    
    except Exception as general_error:
        error_message = str(general_error)
        print(f" : {error_message}")
        
        return None


app = create_application()

retriever = initialize_retriever()

set_retriever(retriever)


@app.on_event("startup")
async def startup_event():
 
    
    if retriever is not None:
        print("Système  opérationnel")
    else:
        print("Système  non disponible")
    


@app.on_event("shutdown")
async def shutdown_event():
    print("\n Arrêt de l'API...")
