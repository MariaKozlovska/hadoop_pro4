import time

with open("pixels.txt", "r") as f:
    pixels = [line.strip() for line in f if line.strip()]

start = time.time()

counts = {}

for p in pixels:
    if p in counts:
        counts[p] += 1
    else:
        counts[p] = 1

end = time.time()

print("\nSEQUENTIAL RESULT")
print("===================")
print("Unique colors:", len(counts))
print("Time:", end - start, "sec")
