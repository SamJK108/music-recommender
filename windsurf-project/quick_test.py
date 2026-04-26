try:
    from app import MusicRecommender
    print("✅ Import successful")
    
    r = MusicRecommender()
    print("✅ Recommender created")
    
    recs = r.recommend_songs(['Blinding Lights'], 'focus', 3)
    print(f"✅ Generated {len(recs)} recommendations")
    
    if recs:
        print(f"✅ First recommendation: {recs[0]['title']}")
        print("🎉 ML system is working perfectly!")
    else:
        print("❌ No recommendations generated")
        
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
