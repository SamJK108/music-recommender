#!/usr/bin/env python3
"""
Test the fix for 'invalid index to scalar variable' error
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_single_song():
    """Test with single song input like 'willow'"""
    try:
        from app import MusicRecommender
        recommender = MusicRecommender()
        
        # Test with single song
        recommendations = recommender.recommend_songs(["willow"], "relax", 5)
        
        print(f"✅ Test passed! Generated {len(recommendations)} recommendations")
        
        if recommendations:
            print("Sample recommendations:")
            for i, rec in enumerate(recommendations[:3]):
                print(f"   {i+1}. {rec['title']} ({rec['genre']})")
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_multiple_songs():
    """Test with multiple songs"""
    try:
        from app import MusicRecommender
        recommender = MusicRecommender()
        
        # Test with multiple songs
        recommendations = recommender.recommend_songs(["willow", "Blinding Lights"], "focus", 5)
        
        print(f"✅ Multiple songs test passed! Generated {len(recommendations)} recommendations")
        return True
        
    except Exception as e:
        print(f"❌ Multiple songs test failed: {e}")
        return False

if __name__ == "__main__":
    print("🔧 Testing the fix for 'invalid index to scalar variable' error")
    print("=" * 60)
    
    success1 = test_single_song()
    success2 = test_multiple_songs()
    
    if success1 and success2:
        print("\n🎉 All tests passed! The fix is working!")
        print("🚀 Restart the Flask server and try the app again")
    else:
        print("\n❌ Tests failed. The fix needs more work")
