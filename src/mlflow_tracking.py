import mlflow


def start_experiment(experiment_name):
    mlflow.set_experiment(experiment_name)


def log_model_results(model_name, parameters, metrics):

    with mlflow.start_run(run_name=model_name):

        mlflow.log_params(parameters)
        mlflow.log_metrics(metrics)

        print("Experiment:", model_name)
        print("Parameters:", parameters)
        print("Metrics:", metrics)
        print("MLflow tracking completed!")