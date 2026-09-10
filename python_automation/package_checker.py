import sys
import subprocess

package = sys.argv[1]

result = subprocess.run(
    ["pip", "show", package],
    capture_output=True,
    text=True
)

if result.returncode == 0:
    print(f"{package} is installed")
    print(result.stdout)
else:
    print(f"{package} is not installed")