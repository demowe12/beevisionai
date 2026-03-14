from models.pollination_model import PollinationPredictor

predictor = PollinationPredictor()

def run_prediction(bee_score, flower_score, ndvi):

    return predictor.predict(bee_score, flower_score, ndvi)