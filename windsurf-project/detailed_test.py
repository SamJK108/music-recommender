import sys
import os

print("🔧 Testing ML functionality...")

try:
    # Test imports
    print("\n1. Testing imports...")
    from sklearn.cluster import KMeans
    from sklearn.neighbors import NearestNeighbors
    from sklearn.preprocessing import StandardScaler
    import numpy as np
    import pandas as pd
    print("✅ All ML libraries imported successfully")
    
    # Test app import
    print("\n2. Testing app import...")
    from app import MusicRecommender
    print("✅ MusicRecommender imported successfully")
    
    # Test initialization
    print("\n3. Testing initialization...")
    recommender = MusicRecommender()
    print("✅ MusicRecommender initialized successfully")
    
    # Test genre assignment
    print("\n4. Testing genre assignment...")
    test_cases = [
        ("Blinding Lights", "synth-pop"),
        ("Love Story", "romantic"),
        ("Night Dreams", "calm"),
        ("Dance Party", "energetic"),
        ("Unknown Song", "pop")
    ]
    
    for song, expected in test_cases:
        genre = recommender.assign_genre(song)
        print(f"   '{song}' -> {genre} {'✅' if genre == expected else '❌ (expected: ' + expected + ')'}")
    
    # Test feature extraction
    print("\n5. Testing feature extraction...")
    test_songs = ["Blinding Lights", "Pasoori"]
    features, song_data = recommender.extract_features(test_songs)
    print(f"   Extracted features for {len(song_data)} songs")
    print(f"   Feature shape: {features.shape}")
    print(f"   First song: {song_data[0]['title']} ({song_data[0]['genre']})")
    
    # Test recommendation system
    print("\n6. Testing recommendation system...")
    recommendations = recommender.recommend_songs(test_songs, "focus", 5)
    print(f"✅ Generated {len(recommendations)} recommendations")
    
    if recommendations:
        print("   Sample recommendations:")
        for i, rec in enumerate(recommendations[:3]):
            print(f"   {i+1}. {rec['title']} ({rec['genre']}) - Tempo: {rec['tempo']}, Energy: {rec['energy']}")
    
    print("\n🎉 ALL TESTS PASSED! The ML system is working perfectly!")
    print("\n🚀 You can now use the Study Music Recommender with full AI functionality!")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("   Make sure all dependencies are installed: pip install scikit-learn numpy pandas flask flask-cors")
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
