import subprocess
from typing import List, Tuple


def build_cmd(
    chain: str,
    action: str,
    proto=None,
    src=None,
    dst=None,
    dport=None,
    sport=None,
    comment=None,
) -> List[str]:
    cmd = ["iptables", "-A", chain]
    if proto:
        cmd += ["-p", proto]
    if src:
        cmd += ["-s", src]
    if dst:
        cmd += ["-d", dst]
    if sport:
        cmd += ["--sport", str(sport)]
    if dport:
        cmd += ["--dport", str(dport)]
    if comment:
        cmd += ["-m", "comment", "--comment", comment[:240]]
    cmd += ["-j", action]
    return cmd


def run(cmd: List[str], dry_run: bool) -> Tuple[bool, str]:
    if dry_run:
        return True, "DRY-RUN: " + " ".join(cmd)
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return True, out.stdout or "ok"
    except subprocess.CalledProcessError as e:
        return False, e.stderr or str(e)
