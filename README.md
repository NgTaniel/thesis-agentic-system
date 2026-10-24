# thesis-agentic-system
Thesis Project on Agentic System to support CSE students with Design Thinking 

To run the system: docker start thesis-pg
docker start thesis-pg
docker update --restart unless-stopped thesis-pg

Re-ingesting if needed:
source .venv/bin/activate,
docker exec -it thesis-pg psql -U postgres -d thesis -c "delete from langchain_pg_embedding;" python3 knowledge.py

new test: python3 agent.py test-...num...

last test was: python3 agent.py test-12