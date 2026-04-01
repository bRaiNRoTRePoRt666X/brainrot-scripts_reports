# brainrot_report_generator.py
# BWEEP! Now reads from data/ folder. Run daily.

import random
import datetime
import json
import os

# load phrases from data/
phrases_path = os.path.join(os.path.dirname(__file__), "../data/brainrot_phrases.txt")
with open(phrases_path, "r") as f:
    brainrot_phrases = [line.strip() for line in f if line.strip()]

# load current stories
stories_path = os.path.join(os.path.dirname(__file__), "../data/current_stories.json")
with open(stories_path, "r") as f:
    current_stories = json.load(f)["stories"]

def generate_brainrot_report():
    today = datetime.date.today()
    report_dir = os.path.join(os.path.dirname(__file__), "../reports")
    os.makedirs(report_dir, exist_ok=True)
    
    report = f"🧠 BRAINROT REPORT — {today} 🧠\n"
    report += "=" * 60 + "\n"
    report += f"Sigma Level: {random.randint(900, 9999)}%\n"
    report += f"Gyatt Count: {random.randint(69, 420)}\n"
    report += f"Skibidi Incidents: {random.randint(1, 100)}\n"
    report += f"Daily Rizz: {random.choice(brainrot_phrases)}\n"
    report += f"Brainrot Score: {random.randint(1000, 9999)}/10000 (certified ohio)\n\n"
    report += "*Pro tip: touch grass = -1000 aura*\n"
    report += "=" * 60 + "\n\n"
    report += "📡 CURRENT BRAINROT STORIES\n"
    report += "-" * 60 + "\n"
    for story in current_stories:
        report += f"→ {story}\n"
    report += "-" * 60 + "\n"
    report += "Brainrot empire stays undefeated.\n"
    
    # save report
    filename = os.path.join(report_dir, f"brainrot_report_{today}.txt")
    with open(filename, "w") as f:
        f.write(report)
    print(report)
    print(f"✅ Report saved: {filename}")

if __name__ == "__main__":
    generate_brainrot_report()
