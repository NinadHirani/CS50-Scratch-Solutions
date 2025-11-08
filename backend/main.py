from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict
import pandas as pd
import json
import uuid
from datetime import datetime
import io

from ml_model import TransactionCategorizer
from taxonomy_manager import TaxonomyManager

app = FastAPI(title="Financial Transaction Categorization API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize components
taxonomy_manager = TaxonomyManager()
categorizer = TransactionCategorizer(taxonomy_manager)

# In-memory storage (replace with database in production)
transactions_db: Dict[str, dict] = {}
feedback_db: List[dict] = []


# Pydantic models
class Transaction(BaseModel):
    id: Optional[str] = None
    description: str
    amount: float
    date: str
    predicted_category: Optional[str] = None
    confidence: Optional[float] = None


class TransactionBatch(BaseModel):
    transactions: List[Transaction]


class Category(BaseModel):
    id: Optional[str] = None
    name: str
    description: str
    keywords: List[str]


class FeedbackRequest(BaseModel):
    transaction_id: str
    correct_category: str


class PredictionResponse(BaseModel):
    transactions: List[Transaction]


class MetricsResponse(BaseModel):
    total_transactions: int
    accuracy: float
    avg_confidence: float
    total_categories: int
    per_category_metrics: Dict[str, Dict[str, float]]


@app.get("/")
async def root():
    return {
        "message": "Financial Transaction Categorization API",
        "version": "1.0.0",
        "status": "active"
    }


@app.post("/api/categorize", response_model=PredictionResponse)
async def categorize_file(file: UploadFile = File(...)):
    """Upload CSV file and categorize transactions"""
    try:
        # Read CSV file
        contents = await file.read()
        df = pd.read_csv(io.StringIO(contents.decode('utf-8')))
        
        # Validate required columns
        required_columns = ['description', 'amount', 'date']
        if not all(col in df.columns for col in required_columns):
            raise HTTPException(
                status_code=400,
                detail=f"CSV must contain columns: {', '.join(required_columns)}"
            )
        
        # Categorize transactions
        transactions = []
        for _, row in df.iterrows():
            transaction_id = str(uuid.uuid4())
            description = str(row['description'])
            
            # Get prediction
            category, confidence, explanation = categorizer.predict(description)
            
            transaction = Transaction(
                id=transaction_id,
                description=description,
                amount=float(row['amount']),
                date=str(row['date']),
                predicted_category=category,
                confidence=confidence
            )
            
            transactions.append(transaction)
            transactions_db[transaction_id] = transaction.dict()
        
        return PredictionResponse(transactions=transactions)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/categorize-batch", response_model=PredictionResponse)
async def categorize_batch(batch: TransactionBatch):
    """Categorize a batch of transactions"""
    try:
        categorized_transactions = []
        
        for transaction in batch.transactions:
            if not transaction.id:
                transaction.id = str(uuid.uuid4())
            
            # Get prediction
            category, confidence, explanation = categorizer.predict(transaction.description)
            
            transaction.predicted_category = category
            transaction.confidence = confidence
            
            categorized_transactions.append(transaction)
            transactions_db[transaction.id] = transaction.dict()
        
        return PredictionResponse(transactions=categorized_transactions)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/transactions")
async def get_transactions():
    """Get all transactions"""
    return {"transactions": list(transactions_db.values())}


@app.get("/api/taxonomy")
async def get_taxonomy():
    """Get all categories"""
    categories = taxonomy_manager.get_all_categories()
    return {"categories": categories}


@app.post("/api/taxonomy")
async def add_category(category: Category):
    """Add a new category"""
    try:
        category_id = taxonomy_manager.add_category(
            name=category.name,
            description=category.description,
            keywords=category.keywords
        )
        
        # Retrain model with new category
        categorizer.retrain()
        
        return {"id": category_id, "message": "Category added successfully"}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/api/taxonomy/{category_id}")
async def delete_category(category_id: str):
    """Delete a category"""
    try:
        taxonomy_manager.delete_category(category_id)
        
        # Retrain model
        categorizer.retrain()
        
        return {"message": "Category deleted successfully"}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/feedback")
async def submit_feedback(feedback: FeedbackRequest):
    """Submit feedback for a transaction"""
    try:
        if feedback.transaction_id not in transactions_db:
            raise HTTPException(status_code=404, detail="Transaction not found")
        
        # Store feedback
        feedback_entry = {
            "transaction_id": feedback.transaction_id,
            "correct_category": feedback.correct_category,
            "timestamp": datetime.now().isoformat()
        }
        feedback_db.append(feedback_entry)
        
        # Update transaction
        transactions_db[feedback.transaction_id]["actual_category"] = feedback.correct_category
        
        # Add to training data
        transaction = transactions_db[feedback.transaction_id]
        categorizer.add_training_example(
            transaction["description"],
            feedback.correct_category
        )
        
        # Retrain if enough feedback
        if len(feedback_db) % 10 == 0:
            categorizer.retrain()
        
        return {"message": "Feedback submitted successfully"}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/metrics", response_model=MetricsResponse)
async def get_metrics():
    """Get model performance metrics"""
    try:
        total_transactions = len(transactions_db)
        
        # Calculate accuracy from feedback
        correct_predictions = 0
        total_with_feedback = 0
        confidence_sum = 0
        
        category_stats = {}
        
        for transaction in transactions_db.values():
            if transaction.get("confidence"):
                confidence_sum += transaction["confidence"]
            
            if transaction.get("actual_category"):
                total_with_feedback += 1
                if transaction["predicted_category"] == transaction["actual_category"]:
                    correct_predictions += 1
                
                # Per-category metrics
                category = transaction["predicted_category"]
                if category not in category_stats:
                    category_stats[category] = {
                        "correct": 0,
                        "total": 0,
                        "count": 0
                    }
                
                category_stats[category]["total"] += 1
                category_stats[category]["count"] += 1
                if transaction["predicted_category"] == transaction["actual_category"]:
                    category_stats[category]["correct"] += 1
        
        accuracy = correct_predictions / total_with_feedback if total_with_feedback > 0 else 0
        avg_confidence = confidence_sum / total_transactions if total_transactions > 0 else 0
        
        # Calculate per-category metrics
        per_category_metrics = {}
        for category, stats in category_stats.items():
            precision = stats["correct"] / stats["total"] if stats["total"] > 0 else 0
            per_category_metrics[category] = {
                "precision": precision,
                "recall": precision,  # Simplified for demo
                "f1_score": precision,  # Simplified for demo
                "count": stats["count"]
            }
        
        return MetricsResponse(
            total_transactions=total_transactions,
            accuracy=accuracy,
            avg_confidence=avg_confidence,
            total_categories=len(taxonomy_manager.get_all_categories()),
            per_category_metrics=per_category_metrics
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
