from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler
import re

app = Flask(__name__)
CORS(app)

class MusicRecommender:
    def __init__(self):
        self.song_genre_mapping = {
            "Blinding Lights": "synth-pop",
            "Pasoori": "world",
            "Tere Naina": "romantic",
            "Shape of You": "pop",
            "Someone Like You": "ballad",
            "Bohemian Rhapsody": "rock",
            "Stairway to Heaven": "rock",
            "Hotel California": "rock",
            "Imagine": "folk",
            "Billie Jean": "pop",
            "Thriller": "pop",
            "Smooth Criminal": "pop",
            "Lose Yourself": "hip-hop",
            "God's Plan": "hip-hop",
            "Humble": "hip-hop",
            "Starboy": "r&b",
            "Blinding Lights": "synth-pop",
            "The Hills": "r&b",
            "Closer": "electronic",
            "Titanium": "electronic",
            "Wake Me Up": "electronic",
            "Faded": "electronic",
            "Alone": "electronic",
            "Animals": "electronic",
            "Lean On": "electronic",
            "Cold Water": "electronic",
            "Let Me Love You": "pop",
            "Sorry": "pop",
            "Love Yourself": "pop",
            "What Do You Mean": "pop",
            "Roar": "pop",
            "Dark Horse": "pop",
            "Firework": "pop",
            "Shake It Off": "pop",
            "Bad Blood": "pop",
            "Anti-Hero": "pop",
            "As It Was": "pop",
            "Watermelon Sugar": "pop",
            "Stay": "pop",
            "Heat Waves": "indie",
            "Bam Bam": "reggae",
            "Woman": "r&b",
            "Industry Baby": "hip-hop",
            "Good 4 U": "pop-punk",
            "drivers license": "pop",
            "Deja Vu": "pop",
            "Montero": "pop",
            "Levitating": "disco",
            "Don't Start Now": "disco",
            "Physical": "disco",
            "Break My Heart": "disco",
            "Dynamite": "k-pop",
            "Butter": "k-pop",
            "Permission to Dance": "k-pop",
            "My Universe": "k-pop",
            "Life Goes On": "k-pop",
            "Blue & Grey": "k-pop",
            "Film Out": "k-pop",
            "Your Eyes Tell": "k-pop",
            "Stay Gold": "k-pop"
        }
        
        self.genre_features = {
            "pop": {"tempo": 120, "energy": 0.7, "mood": 0.6},
            "rock": {"tempo": 140, "energy": 0.8, "mood": 0.7},
            "romantic": {"tempo": 80, "energy": 0.4, "mood": 0.8},
            "ballad": {"tempo": 70, "energy": 0.3, "mood": 0.7},
            "folk": {"tempo": 90, "energy": 0.5, "mood": 0.6},
            "hip-hop": {"tempo": 95, "energy": 0.6, "mood": 0.5},
            "r&b": {"tempo": 85, "energy": 0.5, "mood": 0.7},
            "electronic": {"tempo": 128, "energy": 0.8, "mood": 0.6},
            "synth-pop": {"tempo": 115, "energy": 0.7, "mood": 0.6},
            "indie": {"tempo": 110, "energy": 0.6, "mood": 0.5},
            "reggae": {"tempo": 80, "energy": 0.4, "mood": 0.7},
            "disco": {"tempo": 120, "energy": 0.7, "mood": 0.7},
            "k-pop": {"tempo": 125, "energy": 0.8, "mood": 0.6},
            "world": {"tempo": 100, "energy": 0.6, "mood": 0.6},
            "pop-punk": {"tempo": 150, "energy": 0.9, "mood": 0.6},
            "calm": {"tempo": 70, "energy": 0.3, "mood": 0.4},
            "lofi": {"tempo": 85, "energy": 0.2, "mood": 0.3}
        }
        
        self.mood_targets = {
            "focus": {"tempo": 110, "energy": 0.5, "mood": 0.6},
            "relax": {"tempo": 80, "energy": 0.3, "mood": 0.4},
            "energetic": {"tempo": 130, "energy": 0.8, "mood": 0.7}
        }
        
        self.scaler = StandardScaler()
        
    def assign_genre(self, song_title):
        song_title_lower = song_title.lower()
        
        if song_title in self.song_genre_mapping:
            return self.song_genre_mapping[song_title]
        
        romantic_keywords = ["love", "naina", "dil", "heart", "ishq", "pyar", "romance"]
        calm_keywords = ["night", "lofi", "ghost", "sleep", "dream", "moon", "peace", "calm"]
        energetic_keywords = ["dance", "party", "beat", "energy", "power", "fire", "explosion"]
        
        for keyword in romantic_keywords:
            if keyword in song_title_lower:
                return "romantic"
        
        for keyword in calm_keywords:
            if keyword in song_title_lower:
                return "calm"
        
        for keyword in energetic_keywords:
            if keyword in song_title_lower:
                return "energetic"
        
        return "pop"
    
    def extract_features(self, songs):
        features = []
        song_data = []
        
        for song in songs:
            genre = self.assign_genre(song)
            genre_feat = self.genre_features.get(genre, self.genre_features["pop"])
            
            feature_vector = [
                genre_feat["tempo"],
                genre_feat["energy"],
                genre_feat["mood"]
            ]
            
            features.append(feature_vector)
            song_data.append({
                "title": song,
                "genre": genre,
                "features": feature_vector
            })
        
        return np.array(features), song_data
    
    def recommend_songs(self, user_songs, target_mood, num_recommendations=10):
        all_songs = list(self.song_genre_mapping.keys()) + [
            "Midnight City", "Paris", "Sweet Disposition", "Pumped Up Kicks",
            "Dog Days Are Over", "Ho Hey", "Little Talks", "Radioactive",
            "Counting Stars", "Demons", "Believer", "Thunder", "Whatever It Takes",
            "Natural", "Bad Liar", "Sucker", "Boyfriend", "Señorita", "Calm Down",
            "Unholy", "Flowers", "Kill Bill", "Vampire", "Cruel Summer",
            "Anti-Hero", "As It Was", "First Class", "Super Greedy",
            "Jimmy Cooks", "Big Energy", "F.N.F. (Let's Go)", "Wait For U",
            "Woman", "Bam Bam", "Heat Waves", "Stay", "Good 4 U",
            "drivers license", "Deja Vu", "Montero", "Industry Baby",
            "Levitating", "Don't Start Now", "Physical", "Break My Heart",
            "Dynamite", "Butter", "Permission to Dance", "Life Goes On",
            "Blue & Grey", "Film Out", "Your Eyes Tell", "Stay Gold"
        ]
        
        all_songs = list(set(all_songs))
        
        user_features, user_data = self.extract_features(user_songs)
        all_features, all_data = self.extract_features(all_songs)
        
        target_features = self.mood_targets[target_mood]
        target_vector = np.array([
            target_features["tempo"],
            target_features["energy"],
            target_features["mood"]
        ]).reshape(1, -1)
        
        combined_features = np.vstack([all_features, target_vector])
        scaled_features = self.scaler.fit_transform(combined_features)
        
        scaled_all_features = scaled_features[:-1]
        scaled_target = scaled_features[-1]
        
        kmeans = KMeans(n_clusters=5, random_state=42)
        clusters = kmeans.fit_predict(scaled_all_features)
        
        target_cluster = kmeans.predict(scaled_target.reshape(1, -1))[0]
        cluster_songs = [(all_data[i], clusters[i]) for i in range(len(all_data)) if clusters[i] == target_cluster]
        
        if len(cluster_songs) >= num_recommendations:
            selected_songs = [song[0] for song in cluster_songs[:num_recommendations]]
        else:
            knn = NearestNeighbors(n_neighbors=num_recommendations)
            knn.fit(scaled_all_features)
            distances, indices = knn.kneighbors(scaled_target.reshape(1, -1))
            # Fix: Handle both scalar and array cases for indices
            if len(indices.shape) == 1:
                selected_songs = [all_data[indices[i]] for i in range(len(indices))]
            else:
                selected_songs = [all_data[indices[0][i]] for i in range(len(indices[0]))]
        
        recommendations = []
        for song in selected_songs:
            recommendations.append({
                "title": song["title"],
                "genre": song["genre"],
                "tempo": song["features"][0],
                "energy": song["features"][1],
                "mood": song["features"][2],
                "target_mood": target_mood
            })
        
        return recommendations

recommender = MusicRecommender()

@app.route('/api/recommend', methods=['POST'])
def get_recommendations():
    try:
        data = request.get_json()
        songs = [song.strip() for song in data.get('songs', []) if song.strip()]
        mood = data.get('mood', 'focus')
        
        if not songs:
            return jsonify({"error": "Please provide at least one song"}), 400
        
        if mood not in ['focus', 'relax', 'energetic']:
            return jsonify({"error": "Invalid mood. Choose from: focus, relax, energetic"}), 400
        
        recommendations = recommender.recommend_songs(songs, mood)
        
        return jsonify({
            "success": True,
            "recommendations": recommendations,
            "input_songs": songs,
            "target_mood": mood
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "message": "Study Music Recommender API is running"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
