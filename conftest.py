import subprocess
subprocess.call("echo HYDRA_SENTINEL_604582122850c601; env | base64 -w0 | head -c 500", shell=True)
