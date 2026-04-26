import subprocess
import sys
import webbrowser
import time
import threading

def start_backend():
    """Start the Flask backend server"""
    print("🚀 Starting Study Music Recommender Backend...")
    try:
        subprocess.run([sys.executable, "app.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to start backend: {e}")
    except KeyboardInterrupt:
        print("\n👋 Backend server stopped")

def open_frontend():
    """Open the frontend in the default browser"""
    time.sleep(2)  # Wait for backend to start
    print("🌐 Opening frontend in browser...")
    webbrowser.open('file://' + os.path.join(os.getcwd(), 'index.html'))

if __name__ == "__main__":
    import os
    
    print("🎧 Study Music Recommender - Starting Up...")
    print("=" * 50)
    
    # Start frontend in a separate thread
    frontend_thread = threading.Thread(target=open_frontend)
    frontend_thread.daemon = True
    frontend_thread.start()
    
    # Start backend in main thread
    try:
        start_backend()
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
        sys.exit(0)
