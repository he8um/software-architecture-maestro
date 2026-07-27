# Development Guide

## Requirements

- Python 3.11 or newer
- `jsonschema`

## Test commands

```bash
python -m unittest discover -s tests -v
python software-architecture-maestro/scripts/check_internal_links.py
python software-architecture-maestro/scripts/audit_architecture_repository.py software-architecture-maestro
```

## Packaging

Use the official Skill packager:

```bash
python /home/oai/skills/skill-creator/scripts/package_skill.py software-architecture-maestro dist
```

The distributable filename must remain `skill.zip` and must stay below 25 MB.
