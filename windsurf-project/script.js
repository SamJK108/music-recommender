class StudyMusicRecommender {
    constructor() {
        this.selectedMood = null;
        this.selectedStudyType = null;
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.setupRippleEffect();
    }

    setupEventListeners() {
        // Mood buttons
        document.querySelectorAll('.mood-btn').forEach(btn => {
            btn.addEventListener('click', (e) => this.selectMood(e.target.closest('.mood-btn')));
        });

        // Study type buttons
        document.querySelectorAll('.study-btn').forEach(btn => {
            btn.addEventListener('click', (e) => this.selectStudyType(e.target.closest('.study-btn')));
        });

        // Generate button
        document.getElementById('generate-btn').addEventListener('click', () => this.generatePlaylist());

        // Enter key in textarea
        document.getElementById('song-input').addEventListener('keydown', (e) => {
            if (e.key === 'Enter' && e.ctrlKey) {
                e.preventDefault();
                this.generatePlaylist();
            }
        });
    }

    setupRippleEffect() {
        const generateBtn = document.getElementById('generate-btn');
        
        generateBtn.addEventListener('click', function(e) {
            const ripple = document.createElement('span');
            ripple.classList.add('ripple');
            
            const rect = this.getBoundingClientRect();
            const size = Math.max(rect.width, rect.height);
            const x = e.clientX - rect.left - size / 2;
            const y = e.clientY - rect.top - size / 2;
            
            ripple.style.width = ripple.style.height = size + 'px';
            ripple.style.left = x + 'px';
            ripple.style.top = y + 'px';
            
            this.appendChild(ripple);
            
            setTimeout(() => ripple.remove(), 600);
        });
    }

    selectMood(btn) {
        // Remove active class from all mood buttons
        document.querySelectorAll('.mood-btn').forEach(b => b.classList.remove('active'));
        
        // Add active class to selected button
        btn.classList.add('active');
        this.selectedMood = btn.dataset.mood;
        
        // Add glow effect
        this.addGlowEffect(btn);
    }

    selectStudyType(btn) {
        // Remove active class from all study buttons
        document.querySelectorAll('.study-btn').forEach(b => b.classList.remove('active'));
        
        // Add active class to selected button
        btn.classList.add('active');
        this.selectedStudyType = btn.dataset.study;
        
        // Add glow effect
        this.addGlowEffect(btn);
    }

    addGlowEffect(element) {
        element.style.boxShadow = '0 0 30px rgba(102, 126, 234, 0.6)';
        setTimeout(() => {
            element.style.boxShadow = '';
        }, 300);
    }

    async generatePlaylist() {
        const songInput = document.getElementById('song-input');
        const songs = songInput.value.trim().split(',').map(song => song.trim()).filter(song => song);

        if (songs.length === 0) {
            this.showError('Please enter at least one song title');
            return;
        }

        if (!this.selectedMood) {
            this.showError('Please select a study mood');
            return;
        }

        // Show loading
        this.showLoading();

        try {
            const response = await fetch('http://localhost:5000/api/recommend', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    songs: songs,
                    mood: this.selectedMood,
                    study_type: this.selectedStudyType
                })
            });

            const data = await response.json();

            if (data.success) {
                this.displayResults(data.recommendations);
            } else {
                this.showError(data.error || 'Failed to generate playlist');
            }
        } catch (error) {
            console.error('Error:', error);
            this.showError('Failed to connect to server. Please make sure the backend is running.');
        } finally {
            this.hideLoading();
        }
    }

    showLoading() {
        document.getElementById('loading').style.display = 'block';
        document.getElementById('results').style.display = 'none';
        document.getElementById('generate-btn').disabled = true;
        document.getElementById('generate-btn').style.opacity = '0.6';
    }

    hideLoading() {
        document.getElementById('loading').style.display = 'none';
        document.getElementById('generate-btn').disabled = false;
        document.getElementById('generate-btn').style.opacity = '1';
    }

    displayResults(recommendations) {
        const resultsSection = document.getElementById('results');
        const playlistGrid = document.getElementById('playlist-grid');
        
        // Clear previous results
        playlistGrid.innerHTML = '';
        
        // Create song cards
        recommendations.forEach((song, index) => {
            const card = this.createSongCard(song, index);
            playlistGrid.appendChild(card);
        });
        
        // Show results with animation
        resultsSection.style.display = 'block';
        
        // Scroll to results
        setTimeout(() => {
            resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }, 100);
    }

    createSongCard(song, index) {
        const card = document.createElement('div');
        card.className = `song-card ${song.target_mood}`;
        card.style.animationDelay = `${index * 0.1}s`;
        
        // Generate gradient colors based on mood
        const gradients = {
            focus: ['#8338ec', '#3a86ff'],
            relax: ['#3a86ff', '#06ffa5'],
            energetic: ['#ff6b35', '#f72585']
        };
        
        const [gradientStart, gradientEnd] = gradients[song.target_mood] || gradients.focus;
        
        card.innerHTML = `
            <div class="album-art" style="--gradient-start: ${gradientStart}; --gradient-end: ${gradientEnd};">
                <i class="fas fa-music"></i>
            </div>
            <h3 class="song-title">${song.title}</h3>
            <span class="song-genre">${song.genre}</span>
            <div class="song-features">
                <div class="feature">
                    <i class="fas fa-tachometer-alt"></i>
                    <span>${Math.round(song.tempo)} BPM</span>
                </div>
                <div class="feature">
                    <i class="fas fa-bolt"></i>
                    <span>${Math.round(song.energy * 100)}%</span>
                </div>
                <div class="feature">
                    <i class="fas fa-heart"></i>
                    <span>${Math.round(song.mood * 100)}%</span>
                </div>
            </div>
        `;
        
        // Add click interaction
        card.addEventListener('click', () => this.playSongAnimation(card));
        
        return card;
    }

    playSongAnimation(card) {
        card.style.transform = 'scale(0.95)';
        setTimeout(() => {
            card.style.transform = '';
        }, 150);
        
        // Add a subtle pulse effect
        const albumArt = card.querySelector('.album-art');
        albumArt.style.transform = 'scale(1.1)';
        setTimeout(() => {
            albumArt.style.transform = '';
        }, 300);
    }

    showError(message) {
        // Create error toast
        const toast = document.createElement('div');
        toast.className = 'error-toast';
        toast.innerHTML = `
            <i class="fas fa-exclamation-circle"></i>
            <span>${message}</span>
        `;
        
        // Add toast styles
        toast.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            background: rgba(239, 68, 68, 0.9);
            color: white;
            padding: 16px 20px;
            border-radius: 12px;
            backdrop-filter: blur(10px);
            display: flex;
            align-items: center;
            gap: 10px;
            font-weight: 500;
            z-index: 1000;
            animation: slideInRight 0.3s ease-out;
            max-width: 300px;
        `;
        
        document.body.appendChild(toast);
        
        // Remove after 3 seconds
        setTimeout(() => {
            toast.style.animation = 'slideOutRight 0.3s ease-out';
            setTimeout(() => toast.remove(), 300);
        }, 3000);
    }
}

// Add animations to styles
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// Initialize the app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new StudyMusicRecommender();
});

// Add smooth scroll behavior
document.documentElement.style.scrollBehavior = 'smooth';
