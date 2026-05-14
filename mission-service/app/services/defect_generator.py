import random
from typing import Dict, Any, List

class DefectGenerator:
    """Generate realistic inspection defects for pipeline reports"""
    
    @staticmethod
    def generate_report(mission_duration: int) -> Dict[str, Any]:
        """Generate a random inspection report"""
        defect_types = [
            "gas_leak", "coating_damage", "corrosion", 
            "weld_crack", "denting", "anomaly_detected"
        ]
        
        severity_levels = ["low", "medium", "high", "critical"]
        
        # Generate 0-3 random defects
        num_defects = random.randint(0, 3)
        defects = []
        
        for _ in range(num_defects):
            defect = {
                "type": random.choice(defect_types),
                "severity": random.choice(severity_levels),
                "location_km": round(random.uniform(0, mission_duration / 10), 2),
                "timestamp": f"{random.randint(0, mission_duration)}min"
            }
            defects.append(defect)
        
        # Calculate stats
        distance_covered = round(mission_duration * 0.15, 2)  # 0.15 km per minute
        battery_used = random.randint(5, 30)
        
        report = {
            "inspection_summary": {
                "defects_found": num_defects,
                "distance_covered_km": distance_covered,
                "battery_end_percent": max(70, 100 - battery_used),
                "max_altitude_m": random.randint(15, 50),
                "avg_speed_kmh": round(random.uniform(8, 15), 1)
            },
            "defects": defects,
            "recommendations": [
                "Schedule maintenance" if num_defects > 0 else "No action required",
                "Review high severity defects immediately" if any(d["severity"] in ["high", "critical"] for d in defects) else "Routine checkup sufficient"
            ],
            "thermal_readings": {
                "pipe_temp_c": round(random.uniform(15, 45), 1),
                "ambient_temp_c": round(random.uniform(-5, 30), 1)
            }
        }
        
        return report