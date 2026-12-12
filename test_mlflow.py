from src.mlflow_tracking import (
    start_experiment,
    log_model_results
)

start_experiment("RetailPulse_Experiments")

log_model_results(
    model_name="Random_Forest_Churn",
    parameters={
        "n_estimators": 100,
        "random_state": 42
    },
    metrics={
        "accuracy": 0.85,
        "precision": 0.82,
        "recall": 0.80,
        "f1_score": 0.81
    }
)