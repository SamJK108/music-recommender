import requests
import json

def check_connection():
    try:
        # Test health endpoint
        response = requests.get('http://127.0.0.1:5000/api/health')
        print(f"Health: {response.status_code}")
        print(f"Data: {response.json()}")
        
        # Test recommendation
        data = {"songs": ["Blinding Lights"], "mood": "focus"}
        response2 = requests.post('http://127.0.0.1:5000/api/recommend', json=data)
        print(f"Recommend: {response2.status_code}")
        
        if response2.status_code == 200:
            result = response2.json()
            print(f"Generated {len(result.get('recommendations', []))} recommendations")
            if result.get('recommendations'):
                print(f"First: {result['recommendations'][0]['title']}")
            return True
        else:
            print(f"Error: {response2.text}")
            return False
            
    except Exception as e:
        print(f"Connection failed: {e}")
        return False

if __name__ == "__main__":
    success = check_connection()
    print("✅ API working!" if success else "❌ API failed")
