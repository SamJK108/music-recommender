import requests
import json

def test_api():
    """Test the API endpoints"""
    base_url = "http://127.0.0.1:5000"
    
    print("🔍 Testing API endpoints...")
    
    # Test health endpoint
    try:
        response = requests.get(f"{base_url}/api/health")
        if response.status_code == 200:
            print("✅ Health endpoint working")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Health endpoint failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Cannot connect to server: {e}")
        return False
    
    # Test recommendation endpoint
    try:
        test_data = {
            "songs": ["Blinding Lights", "Pasoori"],
            "mood": "focus"
        }
        
        response = requests.post(
            f"{base_url}/api/recommend",
            json=test_data,
            headers={'Content-Type': 'application/json'}
        )
        
        if response.status_code == 200:
            print("✅ Recommendation endpoint working")
            data = response.json()
            print(f"   Generated {len(data.get('recommendations', []))} recommendations")
            if data.get('recommendations'):
                print(f"   First: {data['recommendations'][0]['title']}")
            return True
        else:
            print(f"❌ Recommendation endpoint failed: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Recommendation test failed: {e}")
        return False

if __name__ == "__main__":
    success = test_api()
    if success:
        print("\n🎉 API is working perfectly!")
        print("🚀 Your Study Music Recommender is ready!")
    else:
        print("\n❌ API issues detected")
        print("Make sure the Flask server is running on http://127.0.0.1:5000")
