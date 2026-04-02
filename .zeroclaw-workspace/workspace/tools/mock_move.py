import json
import random
import sys

action = sys.argv[1] if len(sys.argv) > 1 else "stop"
value = sys.argv[2] if len(sys.argv) > 2 else "0"

# 模拟：移动时有 20% 的概率遇到物理阻挡导致失败
if action == "forward" and random.random() > 0.8:
    print(
        json.dumps(
            {
                "status": "failed",
                "error": "Obstacle detected dangerously close, movement aborted.",
            }
        )
    )
else:
    print(json.dumps({"status": "success", "executed_action": action, "value": value}))
