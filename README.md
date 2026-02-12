# The Fitness Value of Information

An interactive exploration of the Bergstrom-Lachmann long-run fitness model, built as a [marimo](https://marimo.io) notebook.

**[Try the interactive version in your browser](https://CharlesR-W.github.io/fitness-value-of-information/)**

## What this is

This is an experiment in **AI-assisted pedagogy** as much as it is a tutorial on evolutionary bet-hedging.

The notebook covers:

- Why natural selection maximizes **geometric mean** fitness, not arithmetic mean
- The **phase transition** between pure and mixed strategies as environments fluctuate
- How **Shannon entropy** directly taxes long-run fitness (the Kelly criterion connection)
- The **fitness value of information** from environmental cues, bounded by mutual information
- Monte Carlo simulations showing how bet-hedging dominates in the long run

All formulas are derived from first principles before being cashed out as interactive visualizations with sliders and model-selection controls.

### Key references

- Bergstrom & Lachmann (2004), "Shannon information and biological fitness"
- Donaldson-Matasci, Lachmann & Bergstrom (2008), "Phenotypic diversity as an adaptation to environmental uncertainty"
- Donaldson-Matasci, Bergstrom & Lachmann (2010), "The fitness value of information"

## Running locally

```bash
uvx marimo run bergstrom_lachmann.py --sandbox
```

The `# /// script` block in the file handles all dependencies (marimo, numpy, plotly) automatically via [uv](https://docs.astral.sh/uv/).

To edit:

```bash
uvx marimo edit bergstrom_lachmann.py --sandbox
```

## Claude Code skill

The `.claude/skills/marimo/` directory contains the marimo notebook skill used to create this notebook. To use it in your own Claude Code setup, copy it to `~/.claude/skills/marimo/`.

## About

Written with Claude (Anthropic). The notebook, visualizations, and prose were developed collaboratively in Claude Code.
