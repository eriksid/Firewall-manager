# Dev

## Requisitos
- Linux
- Python 3.12, Node 20
- Docker + Compose
- Acesso sudo para iptables no host do agente

## Subir ambiente de dev
make up     # ou docker compose -f deploy/docker-compose.yml up -d
make logs

## Rotas
API: http://localhost:8000/docs
Web: http://localhost:3000

## Codex
codex fix --context docs/tasks.yaml
codex plan --context docs/codex.plan.md

## Segurança
- Sempre dry-run antes de apply
- RBAC: admin aplica, auditor só visualiza
- Audit log no agente e na API
