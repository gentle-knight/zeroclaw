import json
import random
import sys

target = sys.argv[1] if len(sys.argv) > 1 else "unknown"

# 模拟：有 40% 的概率看到目标
if random.random() > 0.6:
    print(json.dumps({"found": True, "description": f"Found {target} standing ahead."}))
else:
    print(json.dumps({"found": False, "description": f"No {target} visible in the current frame."}))
