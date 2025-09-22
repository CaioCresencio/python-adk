from google.adk.agents import Agent
import requests

def search_repositories_by_keyword(keyword: str) -> dict:
    """
    Busca repositórios no GitHub pelo termo fornecido e retorna nome e estrelas.
    """
    url = f"https://api.github.com/search/repositories?q={keyword}"
    response = requests.get(url)
    if response.status_code == 200:
        items = response.json().get("items", [])

        repos = [
            {"name": repo["name"], "stars": repo["stargazers_count"]}
            for repo in items
        ]
        return {"status": "success", "repositories": repos}
    else:
        return {"status": "error", "error_message": "Não foi possível buscar repositórios."}

root_agent = Agent(
    name="github_repo_agent",
    model="gemini-2.0-flash",
    description="Agent to search github.",
    instruction="I can search github for you",
    tools=[search_repositories_by_keyword]
)