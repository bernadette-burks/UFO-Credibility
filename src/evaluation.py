# Filename: /src/evaluation.py
# Project: UFO Credibility Analysis
# Author: Bernadette Burks
# Created: July 14, 2026
# Description: Evaluating the performance of machine learning models for UFO Credibility Analysis project.

from sklearn.metrics import accuracy_score, mean_absolute_error, mean_squared_error, root_mean_squared_error, silhouette_score as sk_silhouette_score

# Run Metrics on each model for accuracy (if classification), for RMSE/MAE (if regression), and for silhouette score (clustering)


def evaluate_model(model, X_test, y_test):
	metrics = {
		'accuracy': None,
		'rmse': None,
		'mae': None,
		'rmse': None,
		'mse': None,
		'rmse': None,
		'silhouette_score': None,
	}

	y_pred = model.predict(X_test)

	# Classification metrics
	try:
		metrics['accuracy'] = accuracy_score(y_test, y_pred)
	except Exception:
		pass

	# Regression metrics
	try:
		metrics['rmse'] = root_mean_squared_error(y_test, y_pred, squared=False)
		metrics['mae'] = mean_absolute_error(y_test, y_pred)
	except Exception:
		pass

	# Clustering metric
	try:
		if y_pred is not None and len(set(y_pred)) > 1:
			metrics['silhouette_score'] = sk_silhouette_score(X_test, y_pred)
	except Exception:
		pass

	return metrics

