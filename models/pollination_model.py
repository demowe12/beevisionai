class PollinationPredictor:

    def predict(self, bee_score, flower_score, ndvi):

        score = (bee_score * 0.4) + (flower_score * 0.3) + (ndvi * 0.3)

        if score > 0.7:
            status = "Excellent Pollination"
        elif score > 0.5:
            status = "Moderate Pollination"
        else:
            status = "Poor Pollination"

        return status, round(score,2)