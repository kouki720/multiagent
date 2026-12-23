# Observability

Tracing minimal via Langfuse.

## Utilisation

    from observability.tracing import trace_context

    with trace_context(name="issue-123", user_id="u1", session_id="s1") as lf:
        # ... travail des agents ...
        pass

## Vérifier une trace

1. Lancer un run instrumenté.
2. Ouvrir http://localhost:3000 → projet `cdc-project2` → Tracing.
3. La trace doit apparaître, groupée par session/user.

## Variables

- `LANGFUSE_HOST`, `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY` dans `.env`.
