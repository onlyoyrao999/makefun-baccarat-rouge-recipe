import os

ENTRY = "Baccarat Rouge 540 — Home Recipe (30 ml, ~18% parfum)\n\nNeed: perfumer's alcohol, amberwood/ambergris accord (Ambroxan-type), saffron oil, jasmine absolute 10%, fir balsam/resin oil, cedarwood oil, dark spray bottle.\n\nBlend concentrate first: 2.0 ml amberwood accord, 1.2 ml cedarwood, 0.8 ml fir resin, 0.6 ml jasmine absolute 10%, 0.4 ml saffron oil (5 ml total). Saffron is the sparkle, jasmine the floral lift; amberwood gives the warm, mineral, sweet glow, fir adds resinous depth, cedar keeps it dry. Go easy on saffron — even one drop too many turns medicinal.\n\nAdd to 25 ml perfumer's alcohol (~18% strength). Shake, seal, macerate in a dark cupboard 14-21 days, shaking gently every few days. Chill 48 hours, filter if cloudy.\n\nSafety: patch-test on inner elbow for 24 hours; never on broken or irritated skin; keep from eyes and flames.\n\nWear: 2 sprays max — neck and one wrist, no rubbing. It blooms after 20 minutes, projects for hours, and lasts longer on fabric. Less is the luxury.\n"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
