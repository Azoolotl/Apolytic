# Cataclysmic Relics

Fabric mod project bootstrap for Minecraft **1.21.11**, Java **21**, Yarn mappings, and Fabric Loader.

## Toolchain

| Component | Version |
|---|---|
| Minecraft | 1.21.11 |
| Java | 21 |
| Fabric Loader | 0.20.1 |
| Yarn | 1.21.11+build.6 |
| Fabric API | 0.141.4+1.21.11 |
| Fabric Loom | 1.14.10 |
| Gradle (CI) | 9.2.1 |

## Build

This repository is currently a build scaffold. Add Java source files and assets under `src/main`, then run:

```bash
gradle clean build
```

The remapped mod JAR will be written to `build/libs/cataclysm-relics-1.0.0.jar`.

GitHub Actions builds on pushes and pull requests to `main`, and on manual workflow dispatch. Download the JAR from the workflow run's **Artifacts** section.

## Expected source layout

- `src/main/java/dev/cataclysmic/relics/` — entrypoints and registration
- `item/` — gem item implementations
- `world/` — ability and destruction systems
- `network/` — custom payloads
- `client/` — client effects
- `src/main/resources/assets/` — models, textures, language, sounds
- `src/main/resources/data/` — damage types and data assets

## Notes

- Do not commit generated `build/` or `.gradle/` directories.
- Keep gameplay authority on the logical server.
- Test destructive abilities in a disposable world.
- The gameplay Java source is not included in this scaffold; the entrypoint classes will arrive with the source-code commit.
