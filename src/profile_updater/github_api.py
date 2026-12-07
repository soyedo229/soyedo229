from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

API_URL = "https://api.github.com"

PROFILE_QUERY = """
query ($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(
      first: 100
      ownerAffiliations: OWNER
      isFork: false
      privacy: PUBLIC
      orderBy: { field: PUSHED_AT, direction: DESC }
    ) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: { field: SIZE, direction: DESC }) {
          edges { size node { name color } }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


class GitHubError(RuntimeError):
    pass


class GitHubClient:
    def __init__(self, token: str | None = None, timeout: float = 20.0) -> None:
        self._token = token
        self._timeout = timeout

    def rest(self, path: str, **params: Any) -> Any:
        query = f"?{urllib.parse.urlencode(params)}" if params else ""
        return self._request("GET", f"{API_URL}{path}{query}")

    def graphql(self, query: str, variables: dict[str, Any]) -> dict[str, Any]:
        if not self._token:
            raise GitHubError("A API GraphQL exige um token (defina GITHUB_TOKEN).")

        payload = self._request(
            "POST", f"{API_URL}/graphql", {"query": query, "variables": variables}
        )
        if payload.get("errors"):
            message = "; ".join(error["message"] for error in payload["errors"])
            raise GitHubError(f"Erro no GraphQL: {message}")
        return payload["data"]

    def fetch_profile(self, username: str) -> dict[str, Any]:
        user = self.graphql(PROFILE_QUERY, {"login": username})["user"]
        if user is None:
            raise GitHubError(f"Usuário '{username}' não encontrado.")
        return user

    def fetch_public_events(self, username: str, per_page: int = 50) -> list[dict[str, Any]]:
        return self.rest(f"/users/{username}/events/public", per_page=per_page)

    def _request(self, method: str, url: str, body: dict[str, Any] | None = None) -> Any:
        headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": "profile-updater",
            "X-GitHub-Api-Version": "2022-11-28",
        }
        if self._token:
            headers["Authorization"] = f"Bearer {self._token}"

        data = None
        if body is not None:
            data = json.dumps(body).encode()
            headers["Content-Type"] = "application/json"

        request = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(request, timeout=self._timeout) as response:
                return json.load(response)
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode(errors="replace")[:200]
            raise GitHubError(f"{method} {url} retornou {exc.code}: {detail}") from exc
        except urllib.error.URLError as exc:
            raise GitHubError(f"Falha de conexão com {url}: {exc.reason}") from exc
