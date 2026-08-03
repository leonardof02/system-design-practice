# System Design Patterns

Colección de prototipos para practicar patrones de **system design** y **patrones de diseño** (Gang of Four, CQRS, cache strategies, etc.).

Cada prototipo vive en su **propio repositorio** y se referencia aquí como un **submódulo de git**, de modo que se puede navegar a cada uno directamente desde GitHub.

## Prototipos

| Prototipo | Descripción | Repo |
|---|---|---|
| [url-shortener-api](./url-shortener-api) | Acortador de URLs con arquitectura hexagonal, CQRS y pipeline de behaviors | [leonardof02/url-shortener-api](https://github.com/leonardof02/url-shortener-api) |

## Estructura

```
system-design-patterns/
├── README.md
├── .gitmodules            # registro de submódulos
├── prototipo-a/           # submódulo → repositorio propio
├── prototipo-b/           # submódulo → repositorio propio
└── ...
```

## Clonar

```bash
git clone --recurse-submodules https://github.com/leonardof02/system-design-patterns.git
```

Para actualizar los submódulos a su último commit:

```bash
git submodule update --remote
```

## Añadir un nuevo prototipo

1. Crea el proyecto dentro de esta carpeta, por ejemplo `rate-limiter/`.
2. Inicializa y sube su propio repositorio:

   ```bash
   cd rate-limiter
   git init -b main
   git add .
   git commit -m "feat: init rate-limiter prototype"
   gh repo create rate-limiter --public --source=. --remote=origin --push
   ```

3. Desde la raíz, registra el submódulo:

   ```bash
   cd ..
   git submodule add https://github.com/<tu-usuario>/rate-limiter.git rate-limiter
   ```

4. Actualiza este README (tabla de prototipos) y haz commit.

> Nota: los submódulos apuntan a un commit específico. Si modificas código dentro de uno,
> los cambios se commit-ean en su propio repositorio y luego se actualiza el puntero aquí.
