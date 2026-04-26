# Test ML functionality
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_ml():
    try:
        # Test 1: Check if sklearn is available
        import sklearn
        print(f"✅ scikit-learn {sklearn.__version__} available")
        
        # Test 2: Test the recommender
        from app import MusicRecommender
        recommender = MusicRecommender()
        print("✅ MusicRecommender initialized")
        
        # Test 3: Generate recommendations
        test_songs = ["Blinding Lights", "Pasoori"]
        recommendations = recommender.recommend_songs(test_songs, "focus", 5)
        
        print(f"✅ Generated {len(recommendations)} recommendations")
        
        if recommendations:
            print("✅ Sample recommendations:")
            for i, rec in enumerate(recommendations[:3]):
                print(f"   {i+1}. {rec['title']} ({rec['genre']})")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    success = test_ml()
    if success:
        print("\n🎉 ML system is working perfectly!")
        print("🚀 Your Study Music Recommender is ready!")
    else:
        print("\n❌ ML system needs fixing")
        print("Run: pip install scikit-learn numpy pandas flask flask-cors")
