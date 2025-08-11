"""
Example usage for mlguardian-agent.

Note: scikit-learn is not a runtime dependency of the package.
Install it if you want to run this example:
pip install scikit-learn
"""

import time
import logging
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris
from mlguardian import MonitoredModel

logging.basicConfig(level=logging.INFO)

def main():
    X, y = load_iris(return_X_y=True)
    clf = RandomForestClassifier(n_estimators=10, random_state=0).fit(X, y)
    mm = MonitoredModel(clf, api_url="http://localhost:8001", model_name="iris_rf_v1")
    try:
        for i in range(10):
            preds = mm.predict(X)
            if i % 2 == 0:
                logging.info("pred sample: %s", preds[:3])
            time.sleep(0.1)
    finally:
        mm.flush(5.0)
        mm.stop()
        logging.info("Done.")

if __name__ == "__main__":
    main()
