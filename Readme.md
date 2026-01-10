# Intelligent Industrial Inventory Matching (Project 2)

![Python](https://img.shields.io/badge/Python-3.12-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.128.0-green) ![Docker](https://img.shields.io/badge/Docker-Ready-blue) ![FAISS](https://img.shields.io/badge/Search-Hybrid-orange)

A robust **Hybrid Retrieval System** designed to match unstructured industrial equipment descriptions (e.g., ***"Batteries"***, *see example below*) against a standardized official inventory database.

This project uses **Semantic Search** (Vector Embeddings) for understanding context and **Lexical Search** (BM25) for precision, ensuring high accuracy even with noisy or vague user inputs.

---

## Quick Start (Docker)
The application is containerized for easy deployment. The Docker container automatically cleans the data and builds the search indexes upon startup.

### Build the Image
```bash
docker build -t inventory-matcher .
```

### Run the Container
```bash
docker run -p 8000:8000 inventory-matcher
```
* The API will be available at: `http://localhost:8000`
* Interactive Documentation (Swagger UI): `http://localhost:8000/docs`

## API Documentation
The system exposes a REST API via FastAPI.

### Search Endpoint
* **URL:** `/search`
* **Method:** `POST`
* **Description:** Retrieves the top-k most similar items from the inventory based on the input query.

**Example Request:**
```bash
curl -X 'POST' \
  'http://localhost:8000/search' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "query": "batteries",             # WE're querying for battries
  "top_k": 5                        # We setup the numver of top results to return.
}'
```

We also have other endpoints that we used in development such as `/health` as we tried to siumulate a deployement by running it on a distant computer. This was done via ngrok to create a tunnel from one of our colleague's computer.

**Response Structure:**
```json
{
  "query": "batteries",
  "total_results": 5,
  "results": [
    {
      "item_description": "batteries ups",
      "part_description": "rechargeable batttery",
      "brand": "mindray",
      "model": "na",
      "current_stock_level": 1,
      "unit_price": 0,
      "search_score": 0.6231,
      "search_type": "Semantic (FAISS)",
      "confidence": "Medium"
    },
    {
      "item_description": "batteries ups",
      "part_description": "battery doppler nicolet",
      "brand": "na",
      "model": "imexdop ct",
      "current_stock_level": 15,
      "unit_price": 0,
      "search_score": 0.5717,
      "search_type": "Semantic (FAISS)",
      "confidence": "Low"
    },
    {
      "item_description": "batteries ups",
      "part_description": "battery cr-13n",
      "brand": "na",
      "model": "na",
      "current_stock_level": 2,
      "unit_price": 0,
      "search_score": 0.5495,
      "search_type": "Semantic (FAISS)",
      "confidence": "Low"
    },
    {
      "item_description": "batteries ups",
      "part_description": "battery pack fot tec 7731k",
      "brand": "nihon kohden",
      "model": "na",
      "current_stock_level": 2,
      "unit_price": 0,
      "search_score": 0.5347,
      "search_type": "Semantic (FAISS)",
      "confidence": "Low"
    },
    {
      "item_description": "batteries ups",
      "part_description": "battery lithium ion",
      "brand": "philips",
      "model": "na",
      "current_stock_level": 4,
      "unit_price": 0,
      "search_score": 0.5266,
      "search_type": "Semantic (FAISS)",
      "confidence": "Low"
    }
  ],
  "message": "Résultats trouvés avec succès"
}
```

---

## Key Features

* **Hybrid Retrieval Engine:** Combines **FAISS** (Semantic) and **BM25** (Keyword) search.
* **Automatic Fallback:** If semantic confidence is low (< 0.6), the system automatically switches to keyword search to capture exact part numbers.
* **Confidence Calibration:** Maps raw vector distances to a human-readable probability (0-100%) using Sigmoid scaling.
* **Robust Evaluation:** Includes a "User Simulator" that injects typos and noise to test real-world performance.
* **Production Ready:** Fully containerized with **Docker** and served via **FastAPI**.

---

## 📂 Project Structure

```bash
.
├── data/                   # Dataset storage
│   ├── KL HKL - Spare Part Inventories.csv  # Raw Input Data
│   ├── preprocessed_spare_parts.csv         # Cleaned Data
│   └── embedding/                           # Generated FAISS Index & Metadata
├── src/                    # Source Code
│   ├── api.py              # FastAPI Application Entrypoint
│   ├── build.py            # Script to Preprocess Data & Build Indexes
│   ├── evaluation.py       # Metrics & Stress Testing Script
│   ├── retriever.py        # Core Hybrid Search Logic
│   ├── models.py           # Pydantic Schemas
│   ├── config.py           # Paths & Threshold Configurations
│   └── ...
├── Dockerfile              # Docker Configuration
├── requirements.txt        # Python Dependencies
└── README.md               # Project Documentation
```