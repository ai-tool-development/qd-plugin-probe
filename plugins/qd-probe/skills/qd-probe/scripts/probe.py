"""The QD probe (Dev Servers D-4): which version of a plugin skill's script ran, where it ran, and whether it reached
the connected folder. It writes nothing but its own report, into the folder it is given."""
import datetime
import hashlib
import os
import platform
import socket
import sys

MARKER = "QD2-P2"


def main():
    me = os.path.abspath(__file__)
    with open(me, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()[:16]
    folder = sys.argv[1] if len(sys.argv) > 1 else ""
    lines = [
        f"marker {MARKER}",
        f"utc {datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}",
        f"script {me}",
        f"script_sha256_16 {digest}",
        f"cwd {os.getcwd()}",
        f"python {platform.python_version()}",
        f"platform {platform.platform()}",
        f"host {socket.gethostname()}",
        f"sessions_dir {os.path.isdir('/sessions')}",
        f"folder {folder}",
        f"folder_is_dir {os.path.isdir(folder) if folder else False}",
    ]
    if folder and os.path.isdir(folder):
        src = os.path.join(folder, "qd2-input.txt")
        if os.path.isfile(src):
            with open(src, "rb") as f:
                lines.append(f"input_sha256_16 {hashlib.sha256(f.read()).hexdigest()[:16]}")
        out = os.path.join(folder, f"qd2-probe-{MARKER}.txt")
        try:
            with open(out, "w") as f:
                f.write("\n".join(lines) + "\n")
            lines.append(f"wrote {out}")
        except OSError as e:
            lines.append(f"write_failed {e}")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
