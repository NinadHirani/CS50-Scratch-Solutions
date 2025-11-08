import json
import uuid
from typing import List, Dict, Optional
from pathlib import Path


class TaxonomyManager:
    """Manages transaction categories and taxonomy"""
    
    def __init__(self, config_path: str = "taxonomy_config.json"):
        self.config_path = Path(config_path)
        self.categories: Dict[str, dict] = {}
        self.load_taxonomy()
    
    def load_taxonomy(self):
        """Load taxonomy from config file"""
        if self.config_path.exists():
            with open(self.config_path, 'r') as f:
                data = json.load(f)
                self.categories = data.get('categories', {})
        else:
            # Initialize with default categories
            self.initialize_default_taxonomy()
            self.save_taxonomy()
    
    def initialize_default_taxonomy(self):
        """Initialize with default financial categories"""
        default_categories = [
            {
                "name": "Groceries",
                "description": "Food and household items",
                "keywords": ["grocery", "supermarket", "food", "walmart", "target", "costco", "whole foods"]
            },
            {
                "name": "Dining",
                "description": "Restaurants and food delivery",
                "keywords": ["restaurant", "cafe", "coffee", "pizza", "burger", "doordash", "ubereats", "grubhub"]
            },
            {
                "name": "Transportation",
                "description": "Gas, public transit, rideshare",
                "keywords": ["gas", "fuel", "uber", "lyft", "taxi", "transit", "parking", "metro"]
            },
            {
                "name": "Utilities",
                "description": "Electric, water, internet, phone",
                "keywords": ["electric", "water", "gas", "internet", "phone", "utility", "comcast", "verizon"]
            },
            {
                "name": "Entertainment",
                "description": "Movies, streaming, events",
                "keywords": ["netflix", "spotify", "movie", "theater", "concert", "game", "entertainment"]
            },
            {
                "name": "Shopping",
                "description": "Retail purchases",
                "keywords": ["amazon", "store", "shop", "retail", "mall", "online"]
            },
            {
                "name": "Healthcare",
                "description": "Medical expenses and pharmacy",
                "keywords": ["doctor", "hospital", "pharmacy", "medical", "health", "clinic", "cvs", "walgreens"]
            },
            {
                "name": "Insurance",
                "description": "Insurance payments",
                "keywords": ["insurance", "premium", "policy", "coverage"]
            },
            {
                "name": "Income",
                "description": "Salary and other income",
                "keywords": ["salary", "paycheck", "deposit", "income", "payment", "transfer"]
            },
            {
                "name": "Other",
                "description": "Miscellaneous transactions",
                "keywords": ["misc", "other", "unknown"]
            }
        ]
        
        for category in default_categories:
            category_id = str(uuid.uuid4())
            self.categories[category_id] = {
                "id": category_id,
                "name": category["name"],
                "description": category["description"],
                "keywords": category["keywords"]
            }
    
    def save_taxonomy(self):
        """Save taxonomy to config file"""
        with open(self.config_path, 'w') as f:
            json.dump({"categories": self.categories}, f, indent=2)
    
    def get_all_categories(self) -> List[dict]:
        """Get all categories"""
        return list(self.categories.values())
    
    def get_category_names(self) -> List[str]:
        """Get list of category names"""
        return [cat["name"] for cat in self.categories.values()]
    
    def get_category_by_id(self, category_id: str) -> Optional[dict]:
        """Get category by ID"""
        return self.categories.get(category_id)
    
    def get_category_by_name(self, name: str) -> Optional[dict]:
        """Get category by name"""
        for category in self.categories.values():
            if category["name"].lower() == name.lower():
                return category
        return None
    
    def add_category(self, name: str, description: str, keywords: List[str]) -> str:
        """Add a new category"""
        # Check if category already exists
        if self.get_category_by_name(name):
            raise ValueError(f"Category '{name}' already exists")
        
        category_id = str(uuid.uuid4())
        self.categories[category_id] = {
            "id": category_id,
            "name": name,
            "description": description,
            "keywords": keywords
        }
        
        self.save_taxonomy()
        return category_id
    
    def update_category(self, category_id: str, name: Optional[str] = None,
                       description: Optional[str] = None, keywords: Optional[List[str]] = None):
        """Update an existing category"""
        if category_id not in self.categories:
            raise ValueError(f"Category ID '{category_id}' not found")
        
        if name is not None:
            self.categories[category_id]["name"] = name
        if description is not None:
            self.categories[category_id]["description"] = description
        if keywords is not None:
            self.categories[category_id]["keywords"] = keywords
        
        self.save_taxonomy()
    
    def delete_category(self, category_id: str):
        """Delete a category"""
        if category_id not in self.categories:
            raise ValueError(f"Category ID '{category_id}' not found")
        
        del self.categories[category_id]
        self.save_taxonomy()
    
    def get_keywords_for_category(self, category_name: str) -> List[str]:
        """Get keywords for a specific category"""
        category = self.get_category_by_name(category_name)
        return category["keywords"] if category else []
    
    def get_all_keywords(self) -> Dict[str, List[str]]:
        """Get all keywords mapped to categories"""
        return {
            cat["name"]: cat["keywords"]
            for cat in self.categories.values()
        }
