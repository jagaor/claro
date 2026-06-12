# Running Claro live on Microsoft Foundry + Foundry IQ

Offline `mock` mode needs nothing. This guide wires the real services
(~15 minutes, works on an Azure free/student subscription).

## 1. Model deployment (Microsoft Foundry)

1. Go to [ai.azure.com](https://ai.azure.com) and create (or open) a project.
2. **Deployments → Deploy model** → pick `gpt-4o` (or any chat model;
   `gpt-4o-mini` works fine and is cheaper).
3. Note the **endpoint** and **API key** (Project → Overview, or the
   deployment's *Consume* tab).

Both endpoint flavors are supported and auto-detected by
[src/claro/providers/foundry.py](../src/claro/providers/foundry.py):

| Flavor | Looks like |
|---|---|
| Azure OpenAI | `https://<resource>.openai.azure.com` |
| Foundry Models | `https://<resource>.services.ai.azure.com` |

## 2. Knowledge base (Foundry IQ / Azure AI Search)

Foundry IQ knowledge bases are built on Azure AI Search:

1. Create an **Azure AI Search** service (Basic tier is plenty; Free tier works
   for this corpus).
2. Copy the service **URL** and an **admin key** into `.env` (next step).
3. Seed the index with the program corpus:

   ```bash
   python scripts/seed_foundry_iq.py
   ```

   This creates the index and uploads every program section as a separate,
   citable chunk (`program_id` + `section` metadata is what lets Claro map
   retrieved text back to rule trees).

4. In the Foundry portal, add a **knowledge base** over that index
   (*Knowledge → Add → Azure AI Search*), named as in
   `FOUNDRY_IQ_KNOWLEDGE_BASE`.

> API surface note: agentic retrieval is a preview API. The client
> ([src/claro/knowledge/foundry_iq.py](../src/claro/knowledge/foundry_iq.py))
> parses several response shapes and the version is configurable via
> `FOUNDRY_IQ_API_VERSION`. If Microsoft moves the preview contract, adjust
> that env var first. **Any retrieval failure degrades gracefully to the
> local emulator and is recorded in the reasoning trace** — a live demo can
> never die on stage.

## 3. Configure and run

```bash
cp .env.example .env
```

```env
CLARO_MODE=foundry
FOUNDRY_ENDPOINT=https://<your-resource>.openai.azure.com
FOUNDRY_API_KEY=<your-key>
FOUNDRY_MODEL_DEPLOYMENT=gpt-4o

FOUNDRY_IQ_SEARCH_ENDPOINT=https://<your-search>.search.windows.net
FOUNDRY_IQ_API_KEY=<admin-key>
FOUNDRY_IQ_KNOWLEDGE_BASE=claro-programs
```

```bash
uvicorn server:app --port 8000
```

`GET /api/health` confirms what's active:
`{"mode": "foundry", "knowledge_backend": "foundry-iq", ...}`.

## What changes in live mode (and what doesn't)

| | mock | foundry |
|---|---|---|
| Fact extraction | pattern-based | LLM structured output, pattern backstop |
| Retrieval | local emulator | **Foundry IQ knowledge base** |
| Verdict computation | rule engine | rule engine — **identical** |
| Narratives & plan prose | templates | LLM-polished, verifier-audited |
| Verifier checks | all run | all run + reflection rewrites |

## Security notes

- Never commit `.env` (already gitignored).
- For production: managed identities / Key Vault instead of keys, and
  Azure AI Content Safety on the input path.
- `pip install opentelemetry-sdk` and configure an exporter to mirror the
  per-step trace into your observability stack — span names are
  `<agent>:<step>` ([src/claro/telemetry.py](../src/claro/telemetry.py)).
