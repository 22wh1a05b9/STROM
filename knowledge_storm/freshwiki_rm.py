# freshwiki_rm.py
import json
from typing import List, Dict, Union

class FreshWikiRetriever:
    def __init__(self, dataset_path: str, k: int = 3):
        self.k = k
        with open(dataset_path, "r", encoding="utf-8") as f:
            self.articles = json.load(f)  # expect list of {"title":..., "content":...}

    def forward(self, query_or_queries: Union[str, List[str]], exclude_urls: List[str] = []):
        queries = [query_or_queries] if isinstance(query_or_queries, str) else query_or_queries
        collected_results = []
        for query in queries:
            matched = sorted(
                self.articles, key=lambda a: query.lower() in a["title"].lower(), reverse=True
            )
            for r in matched[:self.k]:
                collected_results.append({
                    "title": r["title"],
                    "description": r.get("content", ""),
                    "snippets": [r.get("content", "")],
                    "url": r.get("url", "")
                })
        return collected_results
