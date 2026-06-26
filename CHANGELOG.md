# Changelog

All notable changes to this project will be documented in this file.

---

## [1.0.0] - 2026-06-26

### Added
- Fully responsive **Tailwind CSS Glassmorphic Dashboard** in `customer.html`.
- Dynamic customer profile prefill Javascript options for demo purposes.
- Chart.js spending breakdown visualization on the frontend.
- API endpoints: `/health` (liveness), `/api/predict` (JSON validation), `/api/demo` (prefill data), and `/api/predict/file` (batch CSV processor).
- Pydantic models for rigid input validation.
- Standard scikit-learn training fallback (Logistic Regression / Random Forest) inside `model_trainer.py`.
- Automated metrics calculations on the test split (F1, Precision, Recall).
- Python 3.11 configuration in `Dockerfile` and `requirements.txt`.
- GitHub Actions CI/CD workflows and Docker Compose templates.

### Fixed
- **Stateful PCA & KMeans bug**: Fit is now applied exclusively to the training set and saved, aligning prediction mappings for the test set and inference.
- **Offline Fallback bug**: Data Ingestion falls back to local TSV data if MongoDB connection details are missing or fail.
- Copypasta log statements referencing sensor/truck templates.
- Variable naming mismatch for MongoDB URL in scripts vs readme.
