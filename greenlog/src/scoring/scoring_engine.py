class ScoringEngine:
    def __init__(self):
        # Mock emission factors (kg CO2 per km per ton)
        self.emission_factors = {
            "Sea": 0.01,
            "Air": 0.50,
            "Rail": 0.03,
            "Road": 0.10
        }
        # Mock regional risk factors (1.0 = standard, >1.0 = higher risk)
        self.regional_risk = {
            "China": 1.2,
            "EU": 0.8,
            "USA": 1.0,
            "High-Density Port": 1.1
        }

    def calculate_score(self, distance, transport_mode, material_weight=1.0, region="USA"):
        """
        Score = (Distance * Emission Factor) + Regional Risk
        Lower is better/greener.
        """
        ef = self.emission_factors.get(transport_mode, 0.1)
        risk = self.regional_risk.get(region, 1.0)
        
        score = (distance * ef * material_weight) + (risk * 10) # Weighted risk
        return round(score, 2)

    def get_risk_level(self, score):
        if score < 50: return "Low (Green)"
        if score < 200: return "Medium (Yellow)"
        return "High (Red Flag)"

if __name__ == "__main__":
    # engine = ScoringEngine()
    # print(engine.calculate_score(5000, "Sea", region="China"))
    pass
