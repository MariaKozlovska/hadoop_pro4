import time

# 1. SEQUENTIAL LOAD
with open("pixels.txt", "r") as f:
    pixels = [line.strip() for line in f if line.strip()]

start_seq = time.time()

seq = {}
for p in pixels:
    seq[p] = seq.get(p, 0) + 1

end_seq = time.time()
seq_time = end_seq - start_seq

# 2. MAPREDUCE RESULT LOAD
start_mr = time.time()

mr = {}

with open("mr_result.txt", "r") as f:
    for line in f:
        key, value = line.strip().split("\t")
        mr[key] = int(value)

end_mr = time.time()
mr_time = end_mr - start_mr

# 3. TABLE OUTPUT
print("\n===================================")
print("        COMPARISON TABLE")
print("===================================")
print(f"{'Method':<20}{'Time (sec)':<15}{'Items'}")
print("-----------------------------------")
print(f"{'Sequential':<20}{seq_time:<15.6f}{len(seq)}")
print(f"{'MapReduce':<20}{mr_time:<15.6f}{len(mr)}")
print("===================================\n")
