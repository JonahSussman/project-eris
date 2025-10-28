---
allowed-tools: Bash(kantra:*)
description: Analyze the source code of an application for violations using Kantra, a CLI that unifies analysis and transformation capabilities of Konveyor.
---

Ensure that `$1` is `<path/to/source/code>` and `$2` is `<path/to/output/report>`. Then, to run analysis on application source code, run:

```bash
kantra analyze --input=$1 --output=$2
```

Note: if `$2` already exists, Kantra will fail. To overwrite the directory, supply the `--overwrite` flag.

## Additional information

To get all sources and targets, use:

```bash
kantra analyze --list-sources
kantra analyze --list-targets
```

Add targets to the analyze command using multiple `--target=<target>` flags.

IMPORTANT: Try to limit the sources and targets to only those relevant to your application to avoid unnecessary processing of unrelated rules.

To list all providers, use:

```bash
kantra analyze --list-providers
```