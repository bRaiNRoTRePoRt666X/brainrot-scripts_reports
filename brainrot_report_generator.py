# brainrot_report_generator.py
# BWEEP! Your daily brainrot overdose report. Run this bad boy.

import random
import datetime

brainrot_phrases = [
    "skibidi toilet rizz", "sigma male grindset", "gyatt level: OHIO",
    "fanum tax on your aura", "edge lord mogging", "brainrot maxxing",
    "looksmaxxing failed", "meow meow rizzler", "only in ohio"
]

def generate_brainrot_report():
    today = datetime.date.today()
    print(f"🧠 BRAINROT REPORT — {today} 🧠")
    print("=" * 50)
    print(f"Sigma Level: {random.randint(900, 9999)}%")
    print(f"Gyatt Count: {random.randint(69, 420)}")
    print(f"Skibidi Incidents: {random.randint(1, 100)}")
    print(f"Daily Rizz: {random.choice(brainrot_phrases)}")
    print(f"Brainrot Score: {random.randint(1000, 9999)}/10000 (certified ohio)")
    print("\n*Pro tip: touch grass = -1000 aura*")
    print("=" * 50)

if __name__ == "__main__":
    generate_brainrot_report()
