import os

ENTRY = "ETH drops to $1,355 tomorrow. At $1,427 it is the weak leg versus BTC, so a single BTC dip cracks $1,400 and triggers a long-liquidation flush. This call is wrong above $1,480."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
