import json, os
from utils.logger import log

class ArchitectAgent:
    def __init__(self, llm=None):
        self.llm = llm

    def run_step(self, step):
        log(f"Running step: {step['name']}")
        return {"result": f"ArchitectAgent processed {step['id']}", "confidence_score": 0.9}

    def resolve_uncertainty(self, result):
        log("Auto-resolving uncertainty...")
        result["decision"] = "auto"
        result["confidence_score"] = 0.75
        return result

    def save_output(self, phase_id, step_id, result):
        os.makedirs("phase_results", exist_ok=True)
        with open(f"phase_results/{phase_id}_{step_id}.json", "w") as f:
            json.dump(result, f, indent=2)
