# .zeroclaw-workspace/workspace/tools/mock_semantic_map.py
import sys
import json
import math

# 这里模拟底层 C++ 节点维护的完整 v0.1 数据库
V0_1_MAP_DB = {
  "电磁强度": {"avg": 0.2, "max": 0.5, "risk_level": 0},
  "白天黑夜": "DAY",
  "场景类型": "SCENE_INDOOR",
  "地形地貌": [{"type": "TERRAIN_PLAIN", "slope": 0.0, "traversability": 1.0}],
  "目标物": [
    {
      "目标ID": "person_001",
      "目标类型": "人",
      "属性": {
        "地面轮廓": [[1.8, 3.2], [2.2, 3.2], [2.2, 2.8], [1.8, 2.8]], # 给大模型看时必须剔除
      },
      "几何中心坐标": [2.0, 3.0, 0.85],
      "高度": 1.70,
      "朝向": 90.0
    },
    {
      "目标ID": "wall_001",
      "目标类型": "障碍物墙壁",
      "属性": {
        "地面轮廓": [[0.0, 5.0], [5.0, 5.0], [5.0, 5.2], [0.0, 5.2]],
      },
      "几何中心坐标": [2.5, 5.1, 1.5],
      "风险等级": 2
    }
  ]
}

def get_global_env():
    """仅返回全局环境信息"""
    return json.dumps({
        "电磁强度": V0_1_MAP_DB["电磁强度"],
        "白天黑夜": V0_1_MAP_DB["白天黑夜"],
        "场景类型": V0_1_MAP_DB["场景类型"]
    })

def scan_nearby(ego_x=0.0, ego_y=0.0, radius=5.0):
    """扫描指定半径内的目标，并为大模型进行数据'脱水'"""
    nearby_objects = []
    
    for obj in V0_1_MAP_DB["目标物"]:
        ox, oy, _ = obj["几何中心坐标"]
        # 计算平面距离
        dist = math.sqrt((ox - ego_x)**2 + (oy - ego_y)**2)
        
        if dist <= radius:
            # 核心：组装给大模型看的摘要，丢弃"地面轮廓"多边形点阵
            abstract_obj = {
                "目标ID": obj.get("目标ID"),
                "目标类型": obj.get("目标类型"),
                "相对距离": round(dist, 2),
                # 将坐标转换为自然语言方位会更好，这里做简单示意
                "相对方位": f"坐标 ({ox}, {oy})" 
            }
            if "风险等级" in obj:
                abstract_obj["风险等级"] = obj["风险等级"]
                
            nearby_objects.append(abstract_obj)
            
    return json.dumps({"周边目标": nearby_objects})

if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else "env"
    
    if command == "env":
        print(get_global_env())
    elif command == "scan":
        # 假设大模型调用时传入扫描半径
        radius = float(sys.argv[2]) if len(sys.argv) > 2 else 5.0
        print(scan_nearby(radius=radius))
    else:
        print(json.dumps({"error": "Unknown command"}))
