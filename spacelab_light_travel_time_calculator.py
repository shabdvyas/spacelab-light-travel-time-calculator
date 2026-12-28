C=299792.458
TARGETS={"Moon":384400,"Sun":149597870,"Mars (avg)":225_000_000,"Jupiter (avg)":778_500_000,"Saturn (avg)":1_434_000_000,"Neptune (avg)":4_495_000_000,"Voyager 1 (~162 AU)":162*149597870}
def fmt(s):
    if s<120: return f"{s:.2f} seconds"
    if s<7200: return f"{s/60:.1f} minutes"
    return f"{s/3600:.2f} hours"
def main():
    for name,km in TARGETS.items():
        t=km/C; print(f"{name:20s} one-way {fmt(t):>16s} | round trip {fmt(2*t)}")
    for star,ly in [("Proxima Centauri",4.246),("Alpha Centauri",4.37),("Barnard's Star",5.96),("Sirius",8.6)]:
        print(f"{star:20s} light time {ly:.2f} years")
if __name__=="__main__": main()
