from .config import AgentSettings
from .runner import apply


def main() -> None:
    settings = AgentSettings()
    sample_rule = {
        "chain": "INPUT",
        "action": "ACCEPT",
        "proto": "tcp",
        "dport": 22,
        "comment": "allow-ssh",
    }
    ok, output = apply(sample_rule, dry_run=settings.dry_run)
    print(output)
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
