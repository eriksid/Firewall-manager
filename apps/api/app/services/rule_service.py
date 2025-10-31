from typing import List, Tuple

from ..schemas.rule import RuleCreate, RuleOut


class RuleService:
    """Service layer handling firewall rule operations."""

    def __init__(self):
        self._rules: list[RuleOut] = []
        self._next_id = 1

    @classmethod
    def dep(cls) -> "RuleService":
        return cls()

    def list_rules(self) -> List[RuleOut]:
        return self._rules.copy()

    def create_rule(self, payload: RuleCreate) -> RuleOut:
        rule = RuleOut(id=self._next_id, **payload.model_dump())
        self._next_id += 1
        self._rules.append(rule)
        return rule

    def apply_rule(self, rule_id: int, dry_run: bool = True) -> Tuple[bool, str]:
        rule = next((r for r in self._rules if r.id == rule_id), None)
        if not rule:
            return False, f"Rule {rule_id} not found"
        return True, f"DRY-RUN: iptables -A {rule.chain} -j {rule.action}"
