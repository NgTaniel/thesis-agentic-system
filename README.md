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

To purely test further implementation from now in the server, run:
curl -X POST http://localhost:8000/projects -> to get the id
then
curl -X POST http://localhost:8000/projects/{id}/answer -H "Content-Type: application/json" -d '{"answer": "what is a problem statement?"}'

curl -X POST http://localhost:8000/projects/3d0bafd1-bc9c-47ab-86b7-c18a96d3fb26/answer -H "Content-Type: application/json" -d '{"answer": "what is a problem statement?"}'