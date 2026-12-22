# CDC Project 2 — Multi-Agent Coding System

Orchestrateur + 3 agents (Dev, Test, Deployment) avec A2A, MCP et LSP.

## Prérequis
- Docker + Docker Compose
- Python 3.11+ (testé sur 3.13)
- Git

## Installation
1. Copier `.env.example` vers `.env` et remplir les variables.
2. `pip install -r requirements.txt`
3. `docker compose up -d`

## Commandes courantes
- `make install` — installe les dépendances
- `make lint` — lance le linter
- `make test` — lance les tests
- `make up` / `make down` — démarre / arrête l'infra

## Convention de branches
| Préfixe | Usage |
|---|---|
| `feat/...` | nouvelle fonctionnalité |
| `fix/...` | correction |
| `chore/...` | infra, config, CI |
| `docs/...` | documentation |
| `agent/<issue>-<slug>` | branches créées par l'agent Dev |

## Structure du dépôt
- `infra/` — Docker Compose, Postgres, Redis, Langfuse
- `config/` — configuration applicative, client LLM, logging
- `apps/api/` — service HTTP FastAPI
- `packages/shared/` — modèles et contrats communs
- `sandbox/` — conteneur isolé d'exécution
- `observability/` — tracing Langfuse
- `tests/` — tests de fumée
- `docs/` — backlog, DoD, architecture
- `.github/` — CI et templates
