# Testes mínimos

## API
- GET /health => 200 {"status":"ok"}
- POST /v1/rules => 201 com id
- GET /v1/rules => lista inclui regra criada
- POST /v1/rules/{id}/apply?dry_run=true => 202 com "DRY-RUN"

## Agent
- build_cmd gera iptables correto para:
  - INPUT tcp dport 22 ACCEPT
  - OUTPUT udp dport 53 ACCEPT
- run(dry_run) retorna string do comando

## Web
- Tabela lista regras
- Form cria regra
- Botão “Dry-run” mostra comando
