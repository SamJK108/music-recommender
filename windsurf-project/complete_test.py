#!/usr/bin/env python3
"""
Complete test for Study Music Recommender ML functionality
"""

def test_imports():
    """Test all required imports"""
    print("🔍 Testing imports...")
    try:
        import sklearn
        print(f"✅ scikit-learn v{sklearn.__version__}")
        
        from sklearn.cluster import KMeans
        from sklearn.neighbors import NearestNeighbors
        from sklearn.preprocessing import StandardScaler
        print("✅ ML components imported")
        
        import numpy as np
        import pandas as pd
        print(f"✅ numpy v{np.__version__}, pandas v{pd.__version__}")
        
        return True
    except ImportError as e:
        print(f"❌ Import failed: {e}")
        return False

def test_recommender():
    """Test the MusicRecommender class"""
    print("\n🧠 Testing MusicRecommender...")
    try:
        from app import MusicRecommender
        recommender = MusicRecommender()
        print("✅ MusicRecommender initialized")
        
        # Test genre assignment
        genre = recommender.assign_genre("Blinding Lights")
        print(f"✅ Genre assignment: 'Blinding Lights' → {genre}")
        
        # Test feature extraction
        features, song_data = recommender.extract_features(["Blinding Lights", "Pasoori"])
        print(f"✅ Feature extraction: {features.shape}")
        
        # Test recommendations
        recommendations = recommender.recommend_songs(["Blinding Lights"], "focus", 5)
        print(f"✅ Generated {len(recommendations)} recommendations")
        
        if recommendations:
            print(f"✅ First recommendation: {recommendations[0]['title']} ({recommendations[0]['genre']})")
            return True
        else:
            print("❌ No recommendations generated")
            return False
            
    except Exception as e:
        print(f"❌ Recommender test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main test function"""
    print("🎧 Study Music Recommender - Complete ML Test")
    print("=" * 50)
    
    # Test imports
    if not test_imports():
        print("\n❌ Imports failed. Install packages with:")
        print("pip install scikit-learn numpy pandas flask flask-cors")
        return False
    
    # Test recommender
    if not test_recommender():
        print("\n❌ ML functionality failed")
        return False
    
    print("\n🎉 ALL TESTS PASSED!")
    print("🚀 Your Study Music Recommender is ready!")
    print("\n📋 To use the app:")
    print("   1. Start backend: python app.py")
    print("   2. Open frontend: index.html")
    print("   3. Enjoy AI recommendations!")
    
    return True

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
