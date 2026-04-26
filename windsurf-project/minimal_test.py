print("Starting minimal test...")

# Test basic imports
try:
    import sklearn
    print("✅ sklearn imported")
except Exception as e:
    print(f"❌ sklearn failed: {e}")
    exit(1)

try:
    import numpy as np
    print("✅ numpy imported")
except Exception as e:
    print(f"❌ numpy failed: {e}")
    exit(1)

try:
    import pandas as pd
    print("✅ pandas imported")
except Exception as e:
    print(f"❌ pandas failed: {e}")
    exit(1)

# Test ML components
try:
    from sklearn.cluster import KMeans
    from sklearn.neighbors import NearestNeighbors
    from sklearn.preprocessing import StandardScaler
    print("✅ ML components imported")
except Exception as e:
    print(f"❌ ML components failed: {e}")
    exit(1)

# Test app
try:
    from app import MusicRecommender
    r = MusicRecommender()
    print("✅ MusicRecommender created")
    
    # Test recommendation
    recs = r.recommend_songs(['Blinding Lights'], 'focus', 3)
    print(f"✅ Generated {len(recs)} recommendations")
    
    if recs:
        print(f"✅ First: {recs[0]['title']}")
        print("🎉 SUCCESS - ML system working!")
    else:
        print("❌ No recommendations")
        
except Exception as e:
    print(f"❌ App test failed: {e}")
    import traceback
    traceback.print_exc()
