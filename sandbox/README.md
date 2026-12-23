# Sandbox

Conteneur isolé pour exécuter le code généré par les agents.

## Build de l'image

    docker build -t cdc-sandbox:latest -f sandbox/Dockerfile .

## Test manuel

    docker run --rm --network none --memory 512m --cpus 1 --read-only \
      --tmpfs /workspace:rw,size=256m --user sandbox \
      cdc-sandbox:latest python -c "print('hello from sandbox')"

## Limites

- CPU : 1.0
- Mémoire : 512 MB
- Timeout : 600 s (configurable via `MAX_TIME_PER_TASK_SECONDS`)
- Réseau : désactivé (`--network none`)
- Utilisateur : `sandbox` (uid 1000, non-root)

## Utilisation depuis le code

    from sandbox.runner import run_in_sandbox
    result = run_in_sandbox(["python", "-c", "print(1)"])
