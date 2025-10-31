up:
docker compose -f deploy/docker-compose.yml up -d
down:
docker compose -f deploy/docker-compose.yml down
logs:
docker compose -f deploy/docker-compose.yml logs -f --tail=100
test-api:
cd apps/api && pytest -q
test-agent:
cd apps/agent && pytest -q
