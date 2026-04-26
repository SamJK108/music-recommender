# 🎧 Study Music Recommender

A modern AI-powered web application that recommends study music based on your favorite songs and desired study mood.

## ✨ Features

- **AI-Powered Recommendations**: Uses K-means clustering and KNN similarity algorithms
- **Beautiful UI**: Stunning glassmorphism design with gradient animations
- **Mood-Based Selection**: Choose between Focus, Relax, and Energetic study modes
- **Smart Genre Detection**: Automatically categorizes songs using intelligent rules
- **Responsive Design**: Works perfectly on desktop and mobile devices
- **Smooth Animations**: Engaging micro-interactions and transitions

## 🛠️ Tech Stack

- **Backend**: Python Flask with scikit-learn
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **ML Algorithms**: K-means clustering, KNN similarity
- **Design**: Glassmorphism, gradient animations, responsive grid

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone or download the project files**
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the backend server**:
   ```bash
   python app.py
   ```

4. **Open the frontend**:
   - Open `index.html` in your web browser
   - Or use a live server for better development experience

### Usage

1. **Enter your favorite songs** in the text input (comma-separated)
2. **Select your study mood**:
   - 📚 Focus: For deep concentration
   - 😌 Relax: For calm study sessions
   - ⚡ Energetic: For active learning
3. **Choose optional study type** (Reading, Coding, Revision)
4. **Click "Generate Playlist"** to get AI-powered recommendations

## 🧠 How It Works

### Backend Logic

1. **Genre Assignment**: Songs are categorized using:
   - Predefined dictionary for known songs
   - Smart keyword detection (love, night, dance, etc.)
   - Default fallback to pop genre

2. **Feature Extraction**: Each song gets numerical features:
   - Tempo (BPM)
   - Energy level (0-1)
   - Mood score (0-1)

3. **ML Processing**:
   - K-means clustering groups similar songs
   - KNN finds songs matching your target mood
   - StandardScaler normalizes features

4. **Recommendation Generation**: Returns 10 personalized song suggestions

### Frontend Features

- **Glassmorphism Design**: Frosted glass effect with backdrop blur
- **Animated Background**: Floating gradient orbs
- **Interactive Elements**: Hover effects, ripple animations
- **Song Cards**: Beautiful cards with mood-based color coding
- **Loading States**: Smooth transitions and feedback
- **Error Handling**: User-friendly toast notifications

## 🎨 Design Highlights

- **Dark Theme**: Premium music app aesthetic
- **Gradient Backgrounds**: Black → deep purple → neon accents
- **Mood Color Coding**:
  - Focus: Purple glow (#8338ec)
  - Relax: Blue glow (#3a86ff)
  - Energetic: Orange glow (#ff6b35)
- **Responsive Grid**: 2-3 columns on desktop, 1 column on mobile
- **Smooth Animations**: 0.3s ease transitions throughout

## 📱 Mobile Optimization

- Touch-friendly buttons and inputs
- Responsive layout that adapts to screen size
- Optimized animations for mobile performance
- Readable typography on all devices

## 🔧 API Endpoints

### `POST /api/recommend`
Request body:
```json
{
  "songs": ["Blinding Lights", "Pasoori", "Tere Naina"],
  "mood": "focus",
  "study_type": "coding"
}
```

Response:
```json
{
  "success": true,
  "recommendations": [
    {
      "title": "Midnight City",
      "genre": "electronic",
      "tempo": 128,
      "energy": 0.8,
      "mood": 0.6,
      "target_mood": "focus"
    }
  ],
  "input_songs": ["Blinding Lights", "Pasoori", "Tere Naina"],
  "target_mood": "focus"
}
```

### `GET /api/health`
Health check endpoint to verify the server is running.

## 🎵 Sample Songs

The system recognizes hundreds of popular songs across various genres:
- Pop: "Blinding Lights", "Shape of You", "Anti-Hero"
- Rock: "Bohemian Rhapsody", "Stairway to Heaven"
- Hip-Hop: "Lose Yourself", "God's Plan"
- Electronic: "Titanium", "Faded", "Closer"
- K-Pop: "Dynamite", "Butter", "Permission to Dance"
- And many more...

## 🤖 ML Algorithm Details

### K-means Clustering
- Groups songs into 5 clusters based on musical features
- Helps identify similar song patterns
- Enables better recommendation diversity

### KNN Similarity
- Finds nearest neighbors to target mood profile
- Ensures recommendations match user preferences
- Provides accurate mood-based suggestions

## 🎯 Study Mood Profiles

- **Focus**: Tempo 110, Energy 0.5, Mood 0.6
- **Relax**: Tempo 80, Energy 0.3, Mood 0.4
- **Energetic**: Tempo 130, Energy 0.8, Mood 0.7

## 🐛 Troubleshooting

**Common Issues:**

1. **Backend not responding**:
   - Ensure Flask server is running on port 5000
   - Check if all dependencies are installed

2. **CORS errors**:
   - The backend includes CORS handling
   - Make sure both frontend and backend are served properly

3. **Empty recommendations**:
   - Check if songs are entered correctly
   - Verify mood selection is made

4. **Performance issues**:
   - The app is optimized for modern browsers
   - Consider reducing animation quality on slower devices

## 🚀 Future Enhancements

- Spotify API integration for real song data
- User preference learning and personalization
- Playlist export functionality
- Audio preview integration
- Social sharing features
- Advanced mood detection using audio analysis

## 📄 License

This project is for educational purposes. Feel free to use and modify for your learning.

---

**Created with ❤️ for students who love music and coding!**
