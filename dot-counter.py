from pathlib import Path
import random
import cv2
from PIL import Image, ImageDraw

WIDTH = 1000
HEIGHT = 1000
NUM_DOTS = 100

DOT_TYPES = {
    "large": {"radius": 15, "seconds_each": 1},
    "medium": {"radius": 10, "seconds_each": 2},
    "small": {"radius": 5, "seconds_each": 3},
}

out_img = Path("dots.png")

# maybe make these configurable via args later?

def classify_and_calculate(areas):
    # hardcoded thresholds work ok for now
    cnts = {"large": 0, "medium": 0, "small": 0}
    for a in areas:
        if a > 500:
            cnts["large"] += 1
        elif a > 200:
            cnts["medium"] += 1
        else:
            cnts["small"] += 1

    # calc times
    times = {
        name: cnts[name] * DOT_TYPES[name]["seconds_each"]
        for name in DOT_TYPES
    }
    return cnts, times

def generate_image():
    img = Image.new("RGB", (WIDTH, HEIGHT), "black")
    d = ImageDraw.Draw(img)
    
    for _ in range(NUM_DOTS):
        dt = random.choice(list(DOT_TYPES.values()))
        r = dt["radius"]
        x = random.randint(r, WIDTH - r - 1)
        y = random.randint(r, HEIGHT - r - 1)
        d.ellipse((x - r, y - r, x + r, y + r), fill="white")

    img.save(out_img)
    return img

def detect_dots(img_path):
    img = cv2.imread(str(img_path))
    if img is None:
        print("err loading image??")
        raise FileNotFoundError(img_path)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    
    num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(thresh, connectivity=8)
    
    res = []
    for i in range(1, num_labels):
        res.append(int(stats[i, cv2.CC_STAT_AREA]))
        
    return res

generate_image()
print("Generated image:", out_img.resolve())

areas = detect_dots(out_img)
counts, times = classify_and_calculate(areas)

tot_dots = sum(counts.values())
tot_secs = sum(times.values())

print("\n--- DETECTION RESULTS ---")
for k in ("large", "medium", "small"):
    print(f"{k.capitalize()} dots: {counts[k]}")

print(f"Total detected dots: {tot_dots}")

print("\n--- ESTIMATED COUNTING TIME ---")
for k in ("large", "medium", "small"):
    sec_val = DOT_TYPES[k]["seconds_each"]
    print(f"{k.capitalize()}: {counts[k]} x {sec_val} second(s) = {times[k]} seconds")

m, s = divmod(tot_secs, 60)
print(f"\nTOTAL: {tot_secs} seconds ({m} min {s} sec)")

# is this professional enough, mom?