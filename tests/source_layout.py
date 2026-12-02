"""Long values must not move clickable source controls."""
import os
import pathlib
import subprocess
import sys
import tempfile

binary = str(pathlib.Path(sys.argv[1]).resolve())
with tempfile.TemporaryDirectory(prefix="liminalnet-layout-") as folder:
    env = dict(os.environ, LIMINALNET_CONFIG_DIR=folder)
    for width in (80, 120, 160):
        for value in ("short.pcap", "/" + "long-directory/" * 20 + "capture.pcap"):
            result = subprocess.run(
                [binary, "--render", "sources", "--render-width", str(width),
                 "--filter", "udp " * 100, "--read", value, "--record", value],
                env=env, capture_output=True, text=True, encoding="utf-8", timeout=15,
            )
            assert result.returncode == 0, result.stderr
            lines = result.stdout.splitlines()
            for label, row in (("[f] BPF:", 6), ("[i] File:", 8), ("[e] Export:", 10), ("[Enter]", 12)):
                assert label in lines[row], (width, label, row, lines)
print("PASS: source controls stay aligned with mouse targets at 80, 120 and 160 columns")
