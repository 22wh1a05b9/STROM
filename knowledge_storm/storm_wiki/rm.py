# rm.py
import requests
import logging
from typing import Callable, Union, List
import dspy  # make sure this is installed

class SearXNG(dspy.Retrieve):
    def __init__(self, searxng_api_url, searxng_api_key=None, k=3, is_valid_source: Callable = None):
        super().__init__(k=k)
        if not searxng_api_url:
            raise RuntimeError("You must supply searxng_api_url")
        self.searxng_api_url = searxng_api_url
        self.searxng_api_key = searxng_api_key
        self.usage = 0
        self.is_valid_source = is_valid_source or (lambda x: True)

    def get_usage_and_reset(self):
        usage = self.usage
        self.usage = 0
        return {"SearXNG": usage}

    def forward(self, query_or_queries: Union[str, List[str]], exclude_urls: List[str] = []):
        queries = [query_or_queries] if isinstance(query_or_queries, str) else query_or_queries
        self.usage += len(queries)
        collected_results = []
        headers = {"Authorization": f"Bearer {self.searxng_api_key}"} if self.searxng_api_key else {}

        for query in queries:
            try:
                params = {"q": query, "format": "json"}
                response = requests.get(self.searxng_api_url, headers=headers, params=params)
                results = response.json()

                for r in results.get("results", []):
                    if self.is_valid_source(r.get("url")) and r.get("url") not in exclude_urls:
                        collected_results.append({
                            "description": r.get("content", ""),
                            "snippets": [r.get("content", "")],
                            "title": r.get("title", ""),
                            "url": r.get("url"),
                        })
            except Exception as e:
                logging.error(f"Error searching query {query}: {e}")
        return collected_results
# knowledge_storm/storm_wiki/freshwiki.py
class FreshWiki:
    def __init__(self, k=3, is_valid_source: Callable = None):
        """Initialize FreshWiki retriever."""
        self.k = k
        self.usage = 0
        self.is_valid_source = is_valid_source or (lambda x: True)

    def get_usage_and_reset(self):
        usage = self.usage
        self.usage = 0
        return {"FreshWiki": usage}

    def forward(self, query_or_queries: Union[str, List[str]], exclude_urls: List[str] = []):
        """Fake search results for testing."""
        queries = [query_or_queries] if isinstance(query_or_queries, str) else query_or_queries
        self.usage += len(queries)
        collected_results = []

        for query in queries:
            # Generate dummy article content
            for i in range(self.k):
                url = f"https://freshwiki.example.com/{query.replace(' ', '_')}_{i}"
                if url not in exclude_urls and self.is_valid_source(url):
                    collected_results.append({
                        "description": f"Summary for '{query}' article {i+1}.",
                        "snippets": [f"Content snippet of '{query}' article {i+1}."],
                        "title": f"{query.title()} Article {i+1}",
                        "url": url,
                    })
        return collected_results
