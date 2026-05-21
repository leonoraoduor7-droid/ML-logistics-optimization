
import os
from dotenv import load_dotenv

load_dotenv()

class Config:

    # Base directory
    # __file__ is not defined in colab notebooks so we use
    # os.getcwd() instead — returns the current working directory
    # which is always the project root when running in Colab
    BASE_DIR       = os.getcwd()

    # Project Paths
    DATA_RAW        = os.path.join(BASE_DIR, "data", "raw")
    DATA_PROCESSED  = os.path.join(BASE_DIR, "data", "processed")
    DATA_SPLITS     = os.path.join(BASE_DIR, "data", "splits")
    MODELS_DIR      = os.path.join(BASE_DIR, "models")
    OUTPUTS_DIR     = os.path.join(BASE_DIR, "outputs")
    OUTPUTS_EDA     = os.path.join(BASE_DIR, "outputs", "eda")
    OUTPUTS_SHAP    = os.path.join(BASE_DIR, "outputs", "shap")

    # Dataset
    DATASET_FILE    = os.path.join(DATA_RAW,
                                    "DHL_Logistics_Dataset.csv")
    ENGINEERED_FILE = os.path.join(DATA_PROCESSED,
                                    "DHL_Logistics_Engineered.csv")

    # Target columns
    TARGET_CLASS    = "delay_flag"
    TARGET_REG      = "delay_minutes_calc"

    # Split parameters
    RANDOM_STATE    = 42
    TEST_SIZE       = 0.15
    VAL_SIZE        = 0.1765

    # Model parameters
    THRESHOLD       = 0.40
    N_TRIALS        = 60
    CV_FOLDS        = 5

    # API configuration
    API_HOST        = os.getenv("API_HOST",  "0.0.0.0")
    API_PORT        = int(os.getenv("API_PORT", "8000"))

    # Experiment tracking
    MLFLOW_URI          = os.getenv("MLFLOW_TRACKING_URI", "mlruns")
    EXP_CLASSIFICATION  = "delay_classification"
    EXP_REGRESSION      = "eta_regression"
    EXP_DEMAND          = "demand_forecasting"

    # API Keys
    ANTHROPIC_API_KEY   = os.getenv("ANTHROPIC_API_KEY", "")
    WEATHER_API_KEY     = os.getenv("WEATHER_API_KEY",   "")


config = Config()
