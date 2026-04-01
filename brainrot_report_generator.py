# brainrot_report_generator.py
# BWEEP! Your daily brainrot overdose report — NOW powered by CURRENT STORIES.

import random
import datetime

brainrot_phrases = [
    "skibidi toilet rizz", "sigma male grindset", "gyatt level: OHIO",
    "fanum tax on your aura", "edge lord mogging", "brainrot maxxing",
    "looksmaxxing failed", "meow meow rizzler", "only in ohio",
    "level 10 gyatt alert", "aura farming season", "mogging the whole lobby",
    "rizzing up the baddies", "ohio final boss", "skibidi dop dop yes yes",
    "fanum taxing the sigma", "brainrot overdose incoming", "sigma grindset 2024",
    "looksmaxx or die trying", "mewing streak broken", "hawk tuah on that thang",
    "bussin no cap fr", "cap or no cap", "yeat type beat dropping",
    "grimace shake challenge", "caseoh eating the whole menu", "baby gronk rizz",
    "kai cenat mogging", "duke dennis aura check", "touch grass = -5000 aura",
    "edge maxxing failed", "rizzler certified", "gyatt so fat it needs its own zipcode",
    "skibidi rizzler 9000", "sigma male pipeline", "brainrot pipeline leak",
    "only in ohio type beat", "fanum tax evasion", "mewing till i pass out",
    "looksmaxxing arc activated", "aura points negative", "ultimate brainrot grind",
    "great meme reset 2026", "brainrot fatigue hitting different", "6-7/67 officially banished"
]

# CURRENT STORIES — update this daily for fresh brainrot fuel (Apr 1 2026 edition)
current_stories = [
    "The Great Meme Reset of 2026 is going CRAZY fr fr — sigmas ditching skibidi slop for 2016 dank memes",
    "Brainrot fatigue arc activated: everyone collectively touching grass and losing 9000 aura",
    "6-7 / 67 meme officially banished by the Ohio Council — pack it up",
    "Italian Brainrot still lingering like that one uncle who won't leave the cookout",
    "Trump dropping Iran war updates mid-mog — rizzing the whole Middle East no cap",
    "Supreme Court birthright citizenship case: sigma lawyers pulling up with the aura check",
    "NASA Artemis II moon launch prep: first gyatt on the moon incoming? Skibidi dop yes yes"
]

def generate_brainrot_report():
    today = datetime.date.today()
    print(f"🧠 BRAINROT REPORT — {today} 🧠")
    print("=" * 60)
    print(f"Sigma Level: {random.randint(900, 9999)}%")
    print(f"Gyatt Count: {random.randint(69, 420)}")
    print(f"Skibidi Incidents: {random.randint(1, 100)}")
    print(f"Daily Rizz: {random.choice(brainrot_phrases)}")
    print(f"Brainrot Score: {random.randint(1000, 9999)}/10000 (certified ohio)")
    print("\n*Pro tip: touch grass = -1000 aura*")
    print("=" * 60)
    
    print("📡 CURRENT BRAINROT STORIES (fresh from the timeline)")
    print("-" * 60)
    for story in current_stories:
        print(f"→ {story}")
    print("-" * 60)
    print("Brainrot empire stays undefeated. Update stories list tomorrow. WEE-OOO.")

if __name__ == "__main__":
    generate_brainrot_report()
