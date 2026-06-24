import subprocess
from datetime import datetime

print(f"Pipeline started at {datetime.now()}")

subprocess.run(["python", "src/extract.py"])
subprocess.run(["python", "src/transform.py"])
subprocess.run(["python", "src/load.py"])

print(f"Pipeline finished at {datetime.now()}")