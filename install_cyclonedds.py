import os
import subprocess
import tempfile
import shutil

robot_dir = "/Users/eldiyar/Desktop/robot_project/robot"
os.environ["CYCLONEDDS_HOME"] = os.path.join(robot_dir, "cyclonedds/install")

# Download cyclonedds 0.10.2
with tempfile.TemporaryDirectory() as tmpdir:
    print(f"Downloading cyclonedds 0.10.2 to {tmpdir}")
    subprocess.run(
        ["git", "clone", "-b", "releases/0.10.x", "https://github.com/eclipse-cyclonedds/cyclonedds-python.git"],
        cwd=tmpdir,
        check=True
    )
    
    cyclonedds_python_dir = os.path.join(tmpdir, "cyclonedds-python")
    
    # Patch the _Py_IsFinalizing issue
    pysertype_c = os.path.join(cyclonedds_python_dir, "clayer", "pysertype.c")
    print(f"Patching {pysertype_c}")
    with open(pysertype_c, "r") as f:
        content = f.read()
    
    # Replace _Py_IsFinalizing with Py_IsFinalizing
    content = content.replace("_Py_IsFinalizing", "Py_IsFinalizing")
    
    with open(pysertype_c, "w") as f:
        f.write(content)
    
    # Install the patched cyclonedds
    print("Installing patched cyclonedds...")
    subprocess.run(
        ["pip3", "install", "."],
        cwd=cyclonedds_python_dir,
        check=True
    )

print("✅ Done!")
