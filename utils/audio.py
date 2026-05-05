import librosa
import numpy as np

def check_audio(file):
    try:
        y, sr = librosa.load(file, duration=3)
        energy = np.mean(y**2)
        
        if energy < 0.01:
            return 0.4
        else:
            return 0.6
    except:
        return 0.5
