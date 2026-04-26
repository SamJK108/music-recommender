import requests
import json

def test_backend():
    try:
        # Test health endpoint
        response = requests.get('http://localhost:5000/api/health')
        print(f"Health check: {response.status_code}")
        if response.status_code == 200:
            print("✅ Backend is running!")
            print(f"Response: {response.json()}")
        else:
            print("❌ Backend not responding")
            return False
        
        # Test recommendation endpoint
        test_data = {
            "songs": ["Blinding Lights", "Pasoori"],
            "mood": "focus"
        }
        
        response = requests.post('http://localhost:5000/api/recommend', 
                               json=test_data,
                               headers={'Content-Type': 'application/json'})
        
        print(f"\nRecommendation test: {response.status_code}")
        if response.status_code == 200:
            print("✅ Recommendation API working!")
            data = response.json()
            print(f"Found {len(data.get('recommendations', []))} recommendations")
            return True
        else:
            print("❌ Recommendation API failed")
            print(f"Error: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend. Make sure the server is running on port 5000")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_backend()
