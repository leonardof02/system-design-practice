# System Design Patterns

Monorepo de prototipos para practicar patrones de **system design** y **patrones de diseño** (Gang of Four, CQRS, cache strategies, rate limiting, etc.).

Cada prototipo es una carpeta independiente y puede usar **distintas tecnologías o frameworks** (Python, Go, TypeScript, etc.). No hay dependencia entre ellos: se puede explorar, correr y romper cada uno por separado.

## Prototipos

| Prototipo | Descripción | Tech |
|---|---|---|
| [url-shortener-api](./url-shortener-api) | Acortador de URLs: arquitectura hexagonal, CQRS y pipeline de behaviors | Python · FastAPI |

## Estructura

```
system-design-patterns/
├── README.md
├── prototipo-a/           # cualquier lenguaje/framework
│   ├── ...                # código, config y README propios
│   └── .env               # NO se commitea (gitignore por prototipo)
├── prototipo-b/           # otro lenguaje/framework
└── ...
```

## Clonar

```bash
git clone https://github.com/leonardof02/system-design-patterns.git
```

## Añadir un nuevo prototipo

1. Crea la carpeta con el patrón que quieras practicar, por ejemplo `rate-limiter/`.
2. Usa el stack que prefieras y mantén un `.gitignore` propio (cada prototipo gestiona sus secretos/artefactos).
3. Actualiza la tabla de prototipos del README y haz commit.

## Buenas prácticas

- No commits secretos: cada prototipo ignora su `.env` y archivos de entorno.
- Cada prototipo incluye su propio `README.md` con cómo levantarlo.
- Mantén el repo raíz limpio: solo la tabla de prototipos y las carpetas.
