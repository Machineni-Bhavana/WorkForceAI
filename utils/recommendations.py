def generate_recommendations(data):

    rec = []

    if data["MonthlyIncome"] < 5000:
        rec.append(
            "Review employee compensation."
        )

    if data["OverTime"] == "Yes":
        rec.append(
            "Reduce overtime workload."
        )

    if data["DistanceFromHome"] > 15:
        rec.append(
            "Offer hybrid work options."
        )

    if data["JobSatisfaction"] <= 2:
        rec.append(
            "Conduct engagement meeting."
        )

    return rec