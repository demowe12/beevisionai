import random

def yield_prediction(pollination_score, ndvi):

    yield_estimate = (pollination_score * 0.6 + ndvi * 0.4) * 5

    return round(yield_estimate,2)


def risk_level(score):

    if score > 0.75:
        return "Low Risk"
    elif score > 0.5:
        return "Medium Risk"
    else:
        return "High Risk"


def ai_recommendations(bee_score, flower_score):

    rec = []

    if bee_score < 0.5:
        rec.append("Install bee boxes to increase pollinators")

    if flower_score < 0.3:
        rec.append("Increase flowering crop density")

    if not rec:
        rec.append("Pollination conditions look good")

    return rec