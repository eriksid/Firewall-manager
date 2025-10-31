from .iptables_adapter import build_cmd, run


def apply(rule: dict, dry_run: bool = True) -> tuple[bool, str]:
    cmd = build_cmd(**rule)
    return run(cmd, dry_run=dry_run)
