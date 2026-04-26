import sys

def check_package(package_name):
    try:
        __import__(package_name)
        return True
    except ImportError:
        return False

print("🔍 Checking installed packages...")
packages = ["sklearn", "numpy", "pandas", "flask", "flask_cors"]

all_installed = True
for package in packages:
    if check_package(package):
        print(f"✅ {package}")
    else:
        print(f"❌ {package} - NOT INSTALLED")
        all_installed = False

if all_installed:
    print("\n🎉 All packages are installed!")
    
    # Test ML functionality
    print("\n🧠 Testing ML functionality...")
    try:
        from app import MusicRecommender
        r = MusicRecommender()
        recs = r.recommend_songs(['Blinding Lights'], 'focus', 3)
        print(f"✅ Generated {len(recs)} recommendations")
        print("🚀 ML system is working perfectly!")
    except Exception as e:
        print(f"❌ ML test failed: {e}")
else:
    print("\n❌ Some packages are missing. Run: pip install scikit-learn numpy pandas flask flask-cors")
