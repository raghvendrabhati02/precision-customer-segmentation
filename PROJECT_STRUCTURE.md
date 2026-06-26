# Project Directory Structure

Below is an overview of the directory layout and file structures in the **PrecisionCustomer** repository.

```
PrecisionCustomer/
├── .github/
│   └── workflows/
│       └── ci.yml               # GitHub Actions CI/CD configuration
├── assignment/
│   └── assignment.md            # Original template assignment reference
├── config/
│   ├── model.yaml               # Model configuration for scikit-learn searches
│   ├── prediction_schema.yaml    # Inference features and types validation
│   └── schema.yaml              # Training dataset features and columns schema
├── data/
│   └── (optional)               # Local database placeholder for fallback modes
├── docs/
│   ├── api_docs.md              # Detailed API endpoint references
│   ├── deployment.md            # Deployment steps for AWS and docker
│   └── architecture.md          # Machine learning model pipeline details
├── notebooks/
│   ├── EDA.ipynb                # Exploratory Data Analysis notebook
│   ├── Feature_engineering...   # Preprocessing and clustering development
│   ├── Feature_Selection...     # Classification modeling notebooks
│   └── marketing_campaign.csv   # The raw customer dataset (Fallback file)
├── scripts/
│   ├── create_initial_setup.sh  # Unix initial environment creation script
│   └── delete_initial_setup.sh  # Unix environment cleaning script
├── src/
│   ├── __init__.py
│   ├── cloud_storage/           # Simple Storage Service (S3) connection wrapper
│   ├── components/              # Modular pipeline steps
│   │   ├── data_ingestion.py    # Retrieves data from MongoDB or Local TSV fallback
│   │   ├── data_validation.py   # Schema check and evidently drift analysis
│   │   ├── data_transformation.py # Preprocessing pipelines, standard scaling, stateful PCA & K-Means
│   │   ├── data_clustering.py   # CustomerClusteringTransformer fit/transform definition
│   │   ├── model_trainer.py     # Fits LogisticRegression or RandomForest via GridSearchCV
│   │   ├── model_evaluation.py  # Compares trained model vs best production S3 model
│   │   └── model_pusher.py      # Uploads model to S3 bucket or local deployment
│   ├── configuration/           # AWS and MongoDB client initializers
│   ├── constant/                # Core pipeline, S3, and environment variables constants
│   ├── data_access/             # Data access layer for MongoDB operations
│   ├── entity/                  # Pydantic configuration & artifact type definitions
│   ├── exception/               # Custom exception handler CustomerException
│   ├── logger/                  # Custom rotating logger setup
│   ├── ml/                      # Machine learning model and metrics calculators
│   │   └── model/
│   │       ├── estimator.py     # Main CustomerSegmentationModel container
│   │       └── s3_estimator.py  # AWS S3 model wrapper with local file fallbacks
│   └── pipeline/
│       ├── train_pipeline.py    # Training runner coordinating ingestion, transformation, and trainer
│       └── prediction_pipeline.py # Inference runner scaling and predicting incoming requests
├── static/
│   └── css/
│       └── style.css            # Styles, scrollbars, and customized Tailwind styling
├── templates/
│   └── customer.html            # Tailwind CSS responsive frontend dashboard
├── tests/
│   └── (optional)               # Pytest unit testing suite
├── .dockerignore                # Docker ignore files list
├── .gitignore                   # Standard git ignore files list
├── app.py                       # FastAPI entry point, API routes, and templates runner
├── Dockerfile                   # python:3.11-slim container configurations
├── requirements.txt             # Pinned python packages configurations
├── setup.py                     # Python package configurations
└── task.md                      # Task tracker checklist (internal)
```
