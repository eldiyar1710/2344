import os
import sys

# Set paths
robot_dir = "/Users/eldiyar/Desktop/robot_project/robot"
sys.path.insert(0, robot_dir)
sys.path.insert(0, os.path.join(robot_dir, "unitree_sdk2_python"))
os.environ["CYCLONEDDS_HOME"] = os.path.join(robot_dir, "cyclonedds/install")

print("PYTHONPATH:", sys.path)
print("CYCLONEDDS_HOME:", os.environ.get("CYCLONEDDS_HOME"))

try:
    import unitree_sdk2py
    print("✅ Successfully imported unitree_sdk2py!")
    from unitree_sdk2py.core.channel import ChannelFactoryInitialize
    print("✅ Successfully imported ChannelFactoryInitialize!")
except Exception as e:
    print(f"❌ Import error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
