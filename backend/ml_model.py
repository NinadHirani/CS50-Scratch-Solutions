import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, f1_score
import joblib
from typing import Tuple, List, Dict, Optional
from pathlib import Path
import re

from taxonomy_manager import TaxonomyManager


class TransactionCategorizer:
    """ML model for categorizing financial transactions"""
    
    def __init__(self, taxonomy_manager: TaxonomyManager, model_path: str = "model.joblib"):
        self.taxonomy_manager = taxonomy_manager
        self.model_path = Path(model_path)
        self.pipeline: Optional[Pipeline] = None
        self.training_data: List[Tuple[str, str]] = []
        
        # Try to load existing model
        if self.model_path.exists():
            self.load_model()
        else:
            self.initialize_model()
    
    def initialize_model(self):
        """Initialize the ML pipeline"""
        self.pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(
                max_features=1000,
                ngram_range=(1, 2),
                lowercase=True,
                stop_words='english'
            )),
            ('classifier', LogisticRegression(
                max_iter=1000,
                multi_class='multinomial',
                random_state=42
            ))
        ])
        
        # Generate synthetic training data
        self.generate_synthetic_training_data()
        
        # Train initial model
        if len(self.training_data) > 0:
            self.train()
    
    def generate_synthetic_training_data(self):
        """Generate synthetic training data based on taxonomy keywords"""
        categories = self.taxonomy_manager.get_all_categories()
        
        for category in categories:
            category_name = category['name']
            keywords = category['keywords']
            
            # Generate training examples from keywords
            for keyword in keywords:
                # Create variations
                examples = [
                    keyword,
                    keyword.upper(),
                    keyword.capitalize(),
                    f"payment to {keyword}",
                    f"purchase at {keyword}",
                    f"{keyword} store",
                    f"{keyword} online",
                    f"transaction {keyword}",
                ]
                
                for example in examples:
                    self.training_data.append((example, category_name))
        
        # Add some noise and edge cases
        self.add_edge_cases()
    
    def add_edge_cases(self):
        """Add edge cases to training data"""
        edge_cases = [
            ("atm withdrawal", "Other"),
            ("check deposit", "Income"),
            ("wire transfer", "Other"),
            ("refund", "Other"),
            ("cashback", "Other"),
        ]
        self.training_data.extend(edge_cases)
    
    def preprocess_text(self, text: str) -> str:
        """Preprocess transaction description"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters but keep spaces
        text = re.sub(r'[^a-z0-9\s]', ' ', text)
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text
    
    def train(self):
        """Train the model"""
        if len(self.training_data) < 10:
            print("Not enough training data. Need at least 10 examples.")
            return
        
        # Prepare data
        X = [self.preprocess_text(text) for text, _ in self.training_data]
        y = [label for _, label in self.training_data]
        
        # Train model
        self.pipeline.fit(X, y)
        
        # Save model
        self.save_model()
        
        print(f"Model trained with {len(self.training_data)} examples")
    
    def predict(self, description: str) -> Tuple[str, float, Dict]:
        """
        Predict category for a transaction
        
        Returns:
            category: Predicted category name
            confidence: Confidence score (0-1)
            explanation: Dictionary with explanation details
        """
        if self.pipeline is None:
            return "Other", 0.0, {"error": "Model not trained"}
        
        # Preprocess
        processed_text = self.preprocess_text(description)
        
        # Get prediction
        try:
            prediction = self.pipeline.predict([processed_text])[0]
            probabilities = self.pipeline.predict_proba([processed_text])[0]
            
            # Get confidence (max probability)
            confidence = float(np.max(probabilities))
            
            # Get top 3 predictions for explanation
            classes = self.pipeline.classes_
            top_indices = np.argsort(probabilities)[-3:][::-1]
            top_predictions = [
                {"category": classes[i], "probability": float(probabilities[i])}
                for i in top_indices
            ]
            
            # Generate explanation
            explanation = {
                "predicted_category": prediction,
                "confidence": confidence,
                "top_predictions": top_predictions,
                "matched_keywords": self.get_matched_keywords(description, prediction)
            }
            
            return prediction, confidence, explanation
        
        except Exception as e:
            print(f"Prediction error: {e}")
            return "Other", 0.0, {"error": str(e)}
    
    def get_matched_keywords(self, description: str, category: str) -> List[str]:
        """Get keywords that matched for the prediction"""
        description_lower = description.lower()
        keywords = self.taxonomy_manager.get_keywords_for_category(category)
        
        matched = []
        for keyword in keywords:
            if keyword.lower() in description_lower:
                matched.append(keyword)
        
        return matched
    
    def add_training_example(self, description: str, category: str):
        """Add a new training example from user feedback"""
        self.training_data.append((description, category))
    
    def retrain(self):
        """Retrain the model with updated data"""
        if len(self.training_data) >= 10:
            self.train()
    
    def save_model(self):
        """Save the trained model"""
        if self.pipeline is not None:
            joblib.dump(self.pipeline, self.model_path)
            print(f"Model saved to {self.model_path}")
    
    def load_model(self):
        """Load a trained model"""
        try:
            self.pipeline = joblib.load(self.model_path)
            print(f"Model loaded from {self.model_path}")
        except Exception as e:
            print(f"Error loading model: {e}")
            self.initialize_model()
    
    def evaluate(self, test_data: List[Tuple[str, str]]) -> Dict:
        """Evaluate model performance"""
        if self.pipeline is None or len(test_data) == 0:
            return {}
        
        X_test = [self.preprocess_text(text) for text, _ in test_data]
        y_test = [label for _, label in test_data]
        
        predictions = self.pipeline.predict(X_test)
        
        # Calculate metrics
        report = classification_report(y_test, predictions, output_dict=True, zero_division=0)
        
        return {
            "accuracy": report.get("accuracy", 0),
            "macro_f1": report.get("macro avg", {}).get("f1-score", 0),
            "weighted_f1": report.get("weighted avg", {}).get("f1-score", 0),
            "per_class": report
        }
    
    def get_feature_importance(self, description: str, category: str, top_n: int = 10) -> List[Tuple[str, float]]:
        """Get feature importance for explainability"""
        if self.pipeline is None:
            return []
        
        try:
            # Get TF-IDF features
            tfidf = self.pipeline.named_steps['tfidf']
            classifier = self.pipeline.named_steps['classifier']
            
            # Transform text
            processed_text = self.preprocess_text(description)
            features = tfidf.transform([processed_text])
            
            # Get feature names
            feature_names = tfidf.get_feature_names_out()
            
            # Get coefficients for the predicted category
            category_idx = list(classifier.classes_).index(category)
            coefficients = classifier.coef_[category_idx]
            
            # Get non-zero features
            non_zero_indices = features.nonzero()[1]
            
            # Get feature importance
            feature_importance = [
                (feature_names[i], float(coefficients[i] * features[0, i]))
                for i in non_zero_indices
            ]
            
            # Sort by absolute importance
            feature_importance.sort(key=lambda x: abs(x[1]), reverse=True)
            
            return feature_importance[:top_n]
        
        except Exception as e:
            print(f"Error getting feature importance: {e}")
            return []
