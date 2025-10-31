from typing import List

from fastapi import APIRouter, Depends, HTTPException

from ..schemas.rule import RuleCreate, RuleOut
from ..services.rule_service import RuleService

router = APIRouter()


@router.get("/", response_model=List[RuleOut])
def list_rules(svc: RuleService = Depends(RuleService.dep)):
    return svc.list_rules()


@router.post("/", response_model=RuleOut, status_code=201)
def create_rule(payload: RuleCreate, svc: RuleService = Depends(RuleService.dep)):
    return svc.create_rule(payload)


@router.post("/{rule_id}/apply", status_code=202)
def apply_rule(rule_id: int, dry_run: bool = True, svc: RuleService = Depends(RuleService.dep)):
    ok, output = svc.apply_rule(rule_id, dry_run=dry_run)
    if not ok:
        raise HTTPException(400, detail=output)
    return {"applied": True, "dry_run": dry_run, "output": output}
