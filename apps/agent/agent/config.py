from pydantic import BaseSettings


class AgentSettings(BaseSettings):
    dry_run: bool = True

    class Config:
        env_prefix = "AGENT_"
