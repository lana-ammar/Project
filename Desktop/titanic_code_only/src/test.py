# src/test.py - MINIMAL VERSION
import pandas as pd
import joblib
import os

def predict_test():
    print("[TEST] Starting test mode...")
    
    # Load model
    model = joblib.load('models/titanic_pipeline.joblib')
    print("[TEST] Model loaded")
    
    # Load test data
    test_df = pd.read_csv('data/test.csv')
    X_test = test_df.drop(columns=['PassengerId', 'Name', 'Ticket', 'Cabin'])
    
    # Make predictions
    predictions = model.predict(X_test)
    
    # Save to CSV
    os.makedirs('outputs', exist_ok=True)
    result = pd.DataFrame({
        'PassengerId': test_df['PassengerId'],
        'Survived': predictions
    })
    result.to_csv('outputs/predictions.csv', index=False)
    
    print(f"[TEST] Saved {len(predictions)} predictions to outputs/predictions.csv")
    print("[TEST] Done!")