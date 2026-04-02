import json
import random

# 模拟：返回 0.5 到 5.0 米之间的随机距离
dist = round(random.uniform(0.5, 5.0), 2)
print(json.dumps({"distance_meters": dist}))
