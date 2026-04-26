import subprocess
import sys

result = subprocess.run([sys.executable, "-c", """
try:
    import sklearn
    print('scikit-learn:', sklearn.__version__)
    from app import MusicRecommender
    r = MusicRecommender()
    recs = r.recommend_songs(['Blinding Lights'], 'focus', 3)
    print('Recommendations:', len(recs))
    if recs:
        print('First:', recs[0]['title'])
    print('SUCCESS')
except Exception as e:
    print('ERROR:', str(e))
"""], capture_output=True, text=True)

print("Output:")
print(result.stdout)
if result.stderr:
    print("Errors:")
    print(result.stderr)
