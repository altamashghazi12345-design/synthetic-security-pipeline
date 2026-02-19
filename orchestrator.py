import time
import json
import random

def DataSynthesizer():
    events = ["auth_fail", "port_scan", "privilege_escalation", "data_exfil"]
    return {
        "event": random.choice(events),
        "severity": round(random.uniform(0.4, 0.98), 2),
        "timestamp": time.time()
    }

def Validator(log):
    return log["severity"] > 0.5

def Adversary(log):
    return log["event"] == "port_scan"

def LegalScrubber(log):
    log["synthetic"] = True
    return log

def Packager(dataset):
    with open("dataset.json", "w") as f:
        json.dump(dataset, f, indent=2)

dataset = []

for _ in range(50):
    log = DataSynthesizer()
    if not Validator(log):
        continue
    if Adversary(log):
        continue
    log = LegalScrubber(log)
    dataset.append(log)

Packager(dataset)

print("Pipeline completed")
