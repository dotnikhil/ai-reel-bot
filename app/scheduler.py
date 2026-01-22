import os
from pipeline import run_pipeline

count = int(os.getenv("REELS_PER_DAY", 1))
for i in range(count):
    run_pipeline(i)
print("Done")
