import os
import pandas as pd
import joblib

# Load model
model = joblib.load("model.pkl")

INPUT_DIR = "/input/logs"
OUTPUT_FILE = "/output/alerts.csv"

results = []

# Read all log files
for file in os.listdir(INPUT_DIR):
    if file.endswith(".log"):
        path = os.path.join(INPUT_DIR, file)
        
        with open(path, "r") as f:
            logs = f.readlines()
            
            for log in logs:
                log = log.strip()
                
                if log:
                    prediction = model.predict([log])[0]
                    
                    results.append({
                        "log": log,
                        "prediction": prediction
                    })

# Save results
df = pd.DataFrame(results)
df.to_csv(OUTPUT_FILE, index=False)

print("Inference completed. Results saved to alerts.csv")
