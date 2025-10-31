from pydantic import BaseModel, Field, constr


class RuleBase(BaseModel):
    chain: constr(strip_whitespace=True) = Field(..., examples=["INPUT", "OUTPUT", "FORWARD"])
    action: constr(strip_whitespace=True) = Field(..., examples=["ACCEPT", "DROP", "REJECT"])
    proto: constr(strip_whitespace=True) | None = Field(None, examples=["tcp", "udp", "icmp"])
    src: str | None = None
    dst: str | None = None
    dport: int | None = None
    sport: int | None = None
    comment: str | None = None


class RuleCreate(RuleBase):
    pass


class RuleOut(RuleBase):
    id: int
