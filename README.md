# System Design Patterns

Monorepo of prototypes for practicing **system design** and **design patterns** (Gang of Four, CQRS, cache strategies, rate limiting, etc.).

Each prototype is an independent folder and can use **different technologies or frameworks** (Python, Go, TypeScript, etc.). There are no dependencies between them: each one can be explored, run, and broken on its own.

## Prototypes

| Prototype | Description | Tech |
|---|---|---|
| [url-shortener-api](./url-shortener-api) | URL shortener: hexagonal architecture, CQRS, and behavior pipeline | Python · FastAPI |

## Structure

```
system-design-patterns/
├── README.md
├── prototype-a/           # any language/framework
│   ├── ...                # code, config, and its own README
│   └── .env               # NOT committed (per-prototype gitignore)
├── prototype-b/           # another language/framework
└── ...
```

## Clone

```bash
git clone https://github.com/leonardof02/system-design-patterns.git
```

## Add a new prototype

1. Create the folder for the pattern you want to practice, e.g. `rate-limiter/`.
2. Use whatever stack you prefer and keep your own `.gitignore` (each prototype manages its own secrets/artifacts).
3. Update the prototypes table in the README and commit.

## Best practices

- No secret commits: each prototype ignores its `.env` and environment files.
- Each prototype includes its own `README.md` explaining how to run it.
- Keep the root repo clean: only the prototypes table and the folders.
