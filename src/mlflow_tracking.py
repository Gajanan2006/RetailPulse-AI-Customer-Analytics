import mlflow

mlflow.set_experiment("RetailPulse_Forecasting")

with mlflow.start_run():

    mlflow.log_param("model", "Random Forest")
    mlflow.log_param("n_estimators", 100)

    mlflow.log_metric("MAE", 12.5)
    mlflow.log_metric("RMSE", 18.2)

    print("MLflow experiment recorded successfully!")