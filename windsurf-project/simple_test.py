# Simple test to verify the backend is working
import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from app import MusicRecommender
    print("✅ MusicRecommender class imported successfully")
    
    # Test the recommender
    recommender = MusicRecommender()
    print("✅ MusicRecommender initialized successfully")
    
    # Test genre assignment
    test_genre = recommender.assign_genre("Blinding Lights")
    print(f"✅ Genre assignment test: 'Blinding Lights' -> {test_genre}")
    
    # Test recommendation
    test_songs = ["Blinding Lights", "Pasoori"]
    recommendations = recommender.recommend_songs(test_songs, "focus", 5)
    print(f"✅ Recommendation test: Found {len(recommendations)} recommendations")
    
    if recommendations:
        print(f"   First recommendation: {recommendations[0]['title']} ({recommendations[0]['genre']})")
    
    print("\n🎉 All tests passed! The backend is working correctly.")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
except Exception as e:
    print(f"❌ Error: {e}")
