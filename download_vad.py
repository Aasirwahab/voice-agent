import os
import requests

target_dir = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "livekit-plugins",
    "livekit-plugins-silero",
    "livekit",
    "plugins",
    "silero",
    "resources",
)

target_file = os.path.join(target_dir, "silero_vad.onnx")
url = "https://github.com/snakers4/silero-vad/raw/master/src/silero_vad/data/silero_vad.onnx"

print(f"Target: {target_file}")
print(f"Directory exists: {os.path.isdir(target_dir)}")

r = requests.get(url, allow_redirects=True)
print(f"Response status: {r.status_code}, size: {len(r.content)} bytes")

with open(target_file, "wb") as f:
    f.write(r.content)

print(f"File exists: {os.path.isfile(target_file)}")
print(f"File size: {os.path.getsize(target_file)} bytes")
