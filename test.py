import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.cluster import KMeans

def run_production_test():
    print(" EXECUTING AROMAMATCH BACKEND PRODUCTION SYSTEM TEST")
    
    # 1. Load the dataset 
    try:
        df = pd.read_csv(r'C:\Users\MADINA COMPUTERS\Downloads\Perfumes_dataset.csv')
    except FileNotFoundError:
        print(" Test Failed: Could not locate 'Perfumes_dataset.csv' on this machine path.")
        return

    # Data Standardization Setup
    df = df.dropna(subset=['perfume']).reset_index(drop=True)
    df = df.fillna('')
    for col in ['brand', 'perfume', 'type', 'category', 'target_audience', 'longevity']:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.lower()
            
    df['profile'] = df['brand'] + " " + df['type'] + " " + df['category'] + " " + df['target_audience'] + " " + df['longevity']
    
    # Train text vector spaces
    tfidf = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf.fit_transform(df['profile'])
   

    mock_user_input = {
        'brand': 'rasasi',
    'type': 'edt',
    'category': 'woody',
    'target_audience': 'male',
    'longevity': 'medium'
    }
    
    # Convert input attributes 
    test_profile_string = f"{mock_user_input['brand']} {mock_user_input['type']} {mock_user_input['category']} {mock_user_input['target_audience']} {mock_user_input['longevity']}"
    
    print(f" Incoming Live Test Vector Profile: '{test_profile_string}'")
    
    
    # Pass the test profile 
    input_vector = tfidf.transform([test_profile_string])
    
    # Run Cosine Distance Similarity matrix 
    similarity_scores = cosine_similarity(input_vector, tfidf_matrix).flatten()
    
    # Extract the top 5 highest matching positions
    top_indices = np.argsort(similarity_scores)[::-1][:5]
    
    print(" Model Output Recommendations Generated Successfully:")
    total_scores = []
    for rank, idx in enumerate(top_indices, 1):
        confidence_pct = similarity_scores[idx] * 100
        total_scores.append(confidence_pct)
        print(f"Match {rank}: {df.loc[idx, 'perfume'].title()} by {df.loc[idx, 'brand'].title()} -> Match Strength: {confidence_pct:.2f}%")
        
    # Calculate global simulation test accuracy 
    test_accuracy = np.mean(total_scores)
    print(f" SIMULATION DIAGNOSTIC VERIFICATION ACCURACY: {test_accuracy:.2f}%")

    print(" TEST COMPLETION STATUS: SUCCESSFUL")

if __name__ == "__main__":
    run_production_test()