# brainrot_report_generator.py
# BWEEP! Now loads EVERY data file. Reports hit different.

import random
import datetime
import json
import os

base_dir = os.path.join(os.path.dirname(__file__), "../data")

# load everything
with open(os.path.join(base_dir, "brainrot_phrases.txt"), "r") as f:
    brainrot_phrases = [line.strip() for line in f if line.strip()]

with open(os.path.join(base_dir, "current_stories.json"), "r") as f:
    current_stories = json.load(f)["stories"]

with open(os.path.join(base_dir, "brainrot_slang.json"), "r") as f:
    slang_dict = json.load(f)

with open(os.path.join(base_dir, "aura_modifiers.txt"), "r") as f:
    aura_modifiers = [line.strip() for line in f if line.strip()]

with open(os.path.join(base_dir, "sigma_quotes.txt"), "r") as f:
    sigma_quotes = [line.strip() for line in f if line.strip()]

with open(os.path.join(base_dir, "trending_memes.json"), "r") as f:
    meme_rankings = json.load(f)

def generate_brainrot_report():
    today = datetime.date.today()
    report_dir = os.path.join(os.path.dirname(__file__), "../reports")
    os.makedirs(report_dir, exist_ok=True)
    
    # base stats
    sigma_level = random.randint(900, 9999)
    gyatt_count = random.randint(69, 420)
    skibidi_incidents = random.randint(1, 100)
    brainrot_score = random.randint(1000, 9999)
    
    # random aura swing
    aura_event = random.choice(aura_modifiers)
    if "+" in aura_event:
        brainrot_score += int(aura_event.split()[0].replace("+", ""))
    else:
        brainrot_score -= int(aura_event.split()[0].replace("-", ""))
    
    report = f"🧠 BRAINROT REPORT — {today} 🧠\n"
    report += "=" * 70 + "\n"
    report += f"Sigma Level: {sigma_level}%\n"
    report += f"Gyatt Count: {gyatt_count}\n"
    report += f"Skibidi Incidents: {skibidi_incidents}\n"
    report += f"Daily Rizz: {random.choice(brainrot_phrases)}\n"
    report += f"Brainrot Score: {max(0, brainrot_score)}/10000 (certified ohio)\n"
    report += f"Aura Event: {aura_event}\n\n"
    report += "*Pro tip: touch grass = -1000 aura*\n"
    report += "=" * 70 + "\n\n"
    
    report += "📡 CURRENT BRAINROT STORIES\n"
    report += "-" * 70 + "\n"
    for story in current_stories:
        report += f"→ {story}\n"
    report += "-" * 70 + "\n\n"
    
    report += "🗣️ SLANG OF THE DAY\n"
    random_slang = random.choice(list(slang_dict.keys()))
    report += f"{random_slang} — {slang_dict[random_slang]}\n\n"
    
    report += "🔥 SIGMA QUOTE OF THE DAY\n"
    report += f"\"{random.choice(sigma_quotes)}\"\n\n"
    
    report += "🏆 CURRENT MEME TIER LIST\n"
    for tier, memes in meme_rankings.items():
        report += f"{tier}: {', '.join(memes)}\n"
    
    # save
    filename = os.path.join(report_dir, f"brainrot_report_{today}.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(report)
    print(report)
    print(f"✅ FULLY LOADED report saved: {filename}")

if __name__ == "__main__":
    generate_brainrot_report()
