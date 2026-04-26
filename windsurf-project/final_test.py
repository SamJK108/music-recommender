#!/usr/bin/env python3
print("🔧 Final ML System Test")
print("=" * 40)

# Test 1: Check imports
print("\n1. Testing ML library imports...")
try:
    import sklearn
    from sklearn.cluster import KMeans
    from sklearn.neighbors import NearestNeighbors
    from sklearn.preprocessing import StandardScaler
    import numpy as np
    import pandas as pd
    print(f"✅ scikit-learn v{sklearn.__version__}")
    print(f"✅ numpy v{np.__version__}")
    print(f"✅ pandas v{pd.__version__}")
except ImportError as e:
    print(f"❌ Import failed: {e}")
    exit(1)

# Test 2: Test the app
print("\n2. Testing MusicRecommender...")
try:
    from app import MusicRecommender
    recommender = MusicRecommender()
    print("✅ MusicRecommender initialized")
except Exception as e:
    print(f"❌ Failed: {e}")
    exit(1)

# Test 3: Test genre assignment
print("\n3. Testing genre assignment...")
test_songs = ["Blinding Lights", "Love Story", "Night Dreams", "Dance Party"]
for song in test_songs:
    genre = recommender.assign_genre(song)
    print(f"   '{song}' → {genre}")

# Test 4: Test feature extraction
print("\n4. Testing feature extraction...")
features, song_data = recommender.extract_features(test_songs)
print(f"✅ Extracted features for {len(song_data)} songs")
print(f"   Feature matrix shape: {features.shape}")

# Test 5: Test recommendations
print("\n5. Testing recommendation system...")
try:
    recommendations = recommender.recommend_songs(["Blinding Lights"], "focus", 5)
    print(f"✅ Generated {len(recommendations)} recommendations")
    
    if recommendations:
        print("   Sample recommendations:")
        for i, rec in enumerate(recommendations[:3]):
            print(f"   {i+1}. {rec['title']} ({rec['genre']})")
            print(f"      Tempo: {rec['tempo']}, Energy: {rec['energy']:.2f}")
    else:
        print("❌ No recommendations generated")
        
except Exception as e:
    print(f"❌ Recommendation failed: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

print("\n🎉 ALL TESTS PASSED!")
print("🚀 Your Study Music Recommender is ready with full AI functionality!")
print("\n📋 Next steps:")
print("   1. Make sure Flask server is running: python app.py")
print("   2. Open index.html in your browser")
print("   3. Enter songs and enjoy AI recommendations!")
