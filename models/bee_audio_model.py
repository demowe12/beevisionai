import librosa
import numpy as np

class BeeAudioDetector:

    def extract_features(self, audio_path):

        y, sr = librosa.load(audio_path)

        mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)

        return np.mean(mfcc)

    def predict_bee_activity(self, audio_path):

        feature = self.extract_features(audio_path)

        # simple heuristic for hackathon
        if feature > -200:
            return "High Bee Activity", 0.85
        else:
            return "Low Bee Activity", 0.35