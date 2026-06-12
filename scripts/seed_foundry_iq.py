"""Seed the Foundry IQ knowledge base with the program corpus.

Foundry IQ knowledge bases are built on Azure AI Search. This script:
1. creates (or updates) a search index with fields for program metadata,
   section anchors, and content;
2. uploads every section of every program document as a separate,
   citable chunk.

Prerequisites (set in .env):
    FOUNDRY_IQ_SEARCH_ENDPOINT   e.g. https://<name>.search.windows.net
    FOUNDRY_IQ_API_KEY           admin key for the search service
    FOUNDRY_IQ_KNOWLEDGE_BASE    index/knowledge base name

After seeding, create the knowledge base over this index in the Foundry
portal (Knowledge → Add knowledge base) or via the REST API — see
docs/AZURE_FOUNDRY_SETUP.md for the step-by-step guide.

Usage: python scripts/seed_foundry_iq.py
"""

import sys
from pathlib import Path

import httpx

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from claro.config import settings  # noqa: E402
from claro.knowledge import load_corpus  # noqa: E402

INDEX_SCHEMA = {
    "fields": [
        {"name": "chunk_id", "type": "Edm.String", "key": True, "filterable": True},
        {"name": "program_id", "type": "Edm.String", "filterable": True, "facetable": True},
        {"name": "program_name", "type": "Edm.String", "searchable": True},
        {"name": "corpus", "type": "Edm.String", "filterable": True, "facetable": True},
        {"name": "country", "type": "Edm.String", "filterable": True, "facetable": True},
        {"name": "region", "type": "Edm.String", "filterable": True},
        {"name": "locale", "type": "Edm.String", "filterable": True},
        {"name": "section", "type": "Edm.String", "filterable": True},
        {"name": "section_title", "type": "Edm.String", "searchable": True},
        {"name": "content", "type": "Edm.String", "searchable": True},
        {"name": "source", "type": "Edm.String"},
    ]
}


def main() -> int:
    if not settings.iq_search_endpoint or not settings.iq_api_key:
        print("Set FOUNDRY_IQ_SEARCH_ENDPOINT and FOUNDRY_IQ_API_KEY in .env first.")
        return 1

    endpoint = settings.iq_search_endpoint.rstrip("/")
    index_name = settings.iq_knowledge_base
    headers = {"api-key": settings.iq_api_key, "Content-Type": "application/json"}
    api = "api-version={}".format(settings.iq_api_version)

    # 1. Create or update the index.
    response = httpx.put(
        "{}/indexes/{}?{}".format(endpoint, index_name, api),
        headers=headers,
        json=dict(INDEX_SCHEMA, name=index_name),
        timeout=30.0,
    )
    response.raise_for_status()
    print("Index '{}' ready ({})".format(index_name, response.status_code))

    # 2. Upload every section as a citable chunk.
    documents = []
    for program in load_corpus().values():
        for anchor, (title, text) in program.sections.items():
            documents.append(
                {
                    "@search.action": "mergeOrUpload",
                    "chunk_id": "{}-{}".format(program.id, anchor.replace("§", "s").replace(".", "-")),
                    "program_id": program.id,
                    "program_name": program.name,
                    "corpus": program.corpus_id,
                    "country": program.country,
                    "region": program.region,
                    "locale": program.locale,
                    "section": anchor,
                    "section_title": title,
                    "content": text,
                    "source": program.source,
                }
            )

    response = httpx.post(
        "{}/indexes/{}/docs/index?{}".format(endpoint, index_name, api),
        headers=headers,
        json={"value": documents},
        timeout=60.0,
    )
    response.raise_for_status()
    print("Uploaded {} section chunks from {} programs.".format(
        len(documents), len(load_corpus())))
    print("Now create the knowledge base over this index in the Foundry portal "
          "(see docs/AZURE_FOUNDRY_SETUP.md).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
