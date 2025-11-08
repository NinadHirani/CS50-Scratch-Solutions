# AI-Based Financial Transaction Categorization System

A comprehensive, privacy-first financial transaction categorization system powered by machine learning. This system provides automated, accurate, and explainable categorization of financial transactions without relying on external APIs.

## 🌟 Features

### Core Capabilities
- **Automated Categorization**: AI-powered transaction classification using NLP and machine learning
- **Privacy-First**: All processing happens locally - your data never leaves your system
- **Customizable Taxonomy**: Create, edit, and manage your own category structure
- **Explainable AI**: Understand why each transaction was categorized with transparent insights
- **Continuous Learning**: Provide feedback to improve model accuracy over time
- **Batch Processing**: Upload and categorize thousands of transactions instantly
- **Real-time Analytics**: Track model performance with comprehensive metrics

### Technical Features
- **Machine Learning**: TF-IDF + Logistic Regression baseline model
- **RESTful API**: FastAPI backend with comprehensive endpoints
- **Modern UI**: Next.js 14 with React, TypeScript, and Tailwind CSS
- **Confidence Scoring**: Every prediction includes a confidence score
- **Performance Metrics**: F1-score, precision, recall tracking per category
- **Docker Support**: Containerized deployment for easy setup

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (Next.js)                       │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │Dashboard │  │Categorize│  │ Taxonomy │  │Analytics │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
└─────────────────────────────────────────────────────────────┘
                            │
                            │ REST API
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    Backend (FastAPI)                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   ML Model   │  │   Taxonomy   │  │   Metrics    │     │
│  │  (TF-IDF +   │  │   Manager    │  │   Tracker    │     │
│  │   LogReg)    │  │              │  │              │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
                    ┌───────────────┐
                    │  Local Storage│
                    │  (JSON/SQLite)│
                    └───────────────┘
```

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose
- Node.js 22+ (for local development)
- Python 3.11+ (for local development)

### Using Docker (Recommended)

1. **Clone the repository**
```bash
cd /vercel/sandbox
```

2. **Start the services**
```bash
docker-compose up --build
```

3. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

### Local Development

#### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python main.py
```

#### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

## 📖 Usage Guide

### 1. Upload Transactions
- Navigate to the "Categorize" page
- Upload a CSV file with columns: `description`, `amount`, `date`
- Or manually enter transactions one by one
- Click "Categorize" to get AI predictions

### 2. Manage Categories
- Go to "Taxonomy" page
- Add new categories with descriptions and keywords
- Edit or delete existing categories
- Model automatically retrains when taxonomy changes

### 3. Provide Feedback
- Visit the "Feedback" page
- Review categorized transactions
- Correct any misclassifications
- Model improves with each feedback submission

### 4. View Analytics
- Check the "Analytics" page for performance metrics
- Monitor accuracy, confidence scores, and F1-scores
- View per-category performance breakdown

## 🔧 Configuration

### Taxonomy Configuration
Categories are stored in `backend/taxonomy_config.json`:

```json
{
  "categories": {
    "uuid-1": {
      "id": "uuid-1",
      "name": "Groceries",
      "description": "Food and household items",
      "keywords": ["grocery", "supermarket", "food", "walmart"]
    }
  }
}
```

### Default Categories
- Groceries
- Dining
- Transportation
- Utilities
- Entertainment
- Shopping
- Healthcare
- Insurance
- Income
- Other

## 🧠 Machine Learning Model

### Current Implementation
- **Algorithm**: TF-IDF Vectorization + Logistic Regression
- **Features**: Unigrams and bigrams from transaction descriptions
- **Training**: Synthetic data generation from taxonomy keywords + user feedback
- **Evaluation**: F1-score, precision, recall per category

### Model Training
The model automatically:
1. Generates synthetic training data from category keywords
2. Trains on initial dataset
3. Incorporates user feedback
4. Retrains every 10 feedback submissions
5. Saves model state to disk

### Explainability
Each prediction includes:
- Predicted category
- Confidence score (0-1)
- Top 3 alternative predictions
- Matched keywords from taxonomy
- Feature importance scores

## 📊 API Endpoints

### Transactions
- `POST /api/categorize` - Upload CSV and categorize
- `POST /api/categorize-batch` - Categorize batch of transactions
- `GET /api/transactions` - Get all transactions

### Taxonomy
- `GET /api/taxonomy` - Get all categories
- `POST /api/taxonomy` - Add new category
- `DELETE /api/taxonomy/{id}` - Delete category

### Feedback & Metrics
- `POST /api/feedback` - Submit feedback
- `GET /api/metrics` - Get performance metrics

## 🔒 Privacy & Security

### Privacy Features
- **Local Processing**: All ML inference happens on your machine
- **No External APIs**: No data sent to third-party services
- **Data Control**: You own and control all your data
- **Transparent**: Open-source code for full transparency

### Security Best Practices
- Input validation on all endpoints
- CORS configuration for frontend-backend communication
- No sensitive data logging
- Secure file upload handling

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

### Manual Testing
1. Upload sample transactions
2. Verify categorization accuracy
3. Test feedback loop
4. Check analytics metrics
5. Validate taxonomy management

## 📈 Performance Metrics

The system tracks:
- **Overall Accuracy**: Percentage of correct predictions
- **Average Confidence**: Mean confidence across all predictions
- **Per-Category Metrics**: Precision, recall, F1-score for each category
- **Transaction Volume**: Total transactions processed
- **Feedback Impact**: Accuracy improvement from user feedback

## 🛠️ Technology Stack

### Frontend
- Next.js 14 (App Router)
- React 19
- TypeScript
- Tailwind CSS
- Axios for API calls

### Backend
- Python 3.11
- FastAPI
- scikit-learn
- pandas & numpy
- Uvicorn (ASGI server)

### ML/AI
- TF-IDF Vectorization
- Logistic Regression
- Feature extraction & importance
- Continuous learning pipeline

### DevOps
- Docker & Docker Compose
- Git version control
- JSON-based configuration

## 🚧 Future Enhancements

### Planned Features
- [ ] Advanced ML models (BERT, DistilBERT)
- [ ] PostgreSQL database integration
- [ ] User authentication & multi-user support
- [ ] Export reports (PDF, Excel)
- [ ] Anomaly detection
- [ ] Budget tracking integration
- [ ] Mobile app (React Native)
- [ ] Automated model retraining scheduler
- [ ] A/B testing for model improvements
- [ ] Multi-language support

## 🤝 Contributing

Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is open-source and available under the MIT License.

## 🙏 Acknowledgments

- Built for the AI/ML competition
- Inspired by the need for privacy-first financial tools
- Thanks to the open-source community

## 📞 Support

For issues, questions, or feedback:
- Open an issue on GitHub
- Check the API documentation at `/docs`
- Review the code comments for implementation details

## 🎯 Project Goals

This system demonstrates:
1. **Privacy-First AI**: No external API dependencies
2. **Explainable ML**: Transparent decision-making
3. **User Empowerment**: Full control over data and taxonomy
4. **Continuous Improvement**: Learning from user feedback
5. **Production-Ready**: Scalable, documented, and tested

---

**Built with ❤️ for secure, intelligent financial management**
