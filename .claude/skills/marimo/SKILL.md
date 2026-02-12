---
name: marimo
description: Create and manage marimo notebooks — for exploration, learning, or communicating results. Use when user mentions "marimo", "notebook", "exploration notebook", "figures workflow", "teach me about X with a notebook", "interactive article", or wants live figure updates. Covers the full spectrum from quick personal exploration to polished distill.pub-style interactive articles.
---

# Marimo Notebook Workflow

## Step 0: Interview the User (Do This First)

**Before creating or restructuring a notebook, interview the user to understand what they actually need.** Don't pick from a menu — have a brief conversation to surface the right variables.

### What to ask about

These are the dimensions that matter. You don't need to ask all of them — use judgment about which are relevant and non-obvious. Often 2-3 questions suffice.

- **What's the goal?** Exploring an idea? Explaining something to yourself? Communicating results? Accompanying a paper? These blend into each other — a notebook might start as exploration and evolve into communication.
- **Who will see this?** Just you? Collaborators who know the context? Reviewers or public who don't? This determines prose depth and self-containment.
- **What should the reader walk away with?** A specific claim? Intuition for how something works? Ability to reproduce the result? This shapes what gets emphasized.
- **Are there interactive elements that would help?** Sliders to build intuition? Controls to explore parameter space? Or is this static results?
- **What's the relationship to other work?** Part of a paper? Standalone? Will it be published/shared?
- **Should code be visible?** Sometimes the implementation IS the point (e.g., "show me how this algorithm works"). Other times it's clutter.

### Lightweight — don't over-interview

If the user says "make a marimo notebook exploring X" — that's enough context, it's exploration. If they say "teach me about spectral methods" — that's clear too. Only ask when the purpose/audience is genuinely ambiguous or when surfacing a variable would change your approach. One question is often enough: "Will anyone else see this, or is it just for you?"

### Purpose Profiles (rough guides — not rigid categories)

These are defaults for common cases. Real notebooks blend these. Use them as starting points, not templates.

| | Exploration | Teaching/Learning | Communication | Paper Supplement |
|---|---|---|---|---|
| **Code visibility** | Hide all | Show when instructive | Hide all | Hide all |
| **Prose depth** | Minimal | Guided, builds intuition | Rich narrative (distill.pub-style) | Concise + reproducibility |
| **Figures** | Fast & functional | Annotated, labeled for learning | Publication-ready, interactive | Publication-ready + export |
| **Self-containment** | Low | High | High | Very high |
| **Interactivity** | For iteration | Central — sliders build intuition | Where it deepens understanding | Minimal |
| **Dependencies** | Whatever works | Pinned | Pinned | Pinned + documented |

## Running Notebooks

**Display mode** (hides code, default for showing to user):
```bash
marimo run notebook.py --headless --port 2718 &
```

**Standalone Chromium window** (not a browser tab):

Before opening a new window, **check if one already exists** for this port:
```bash
# Check for existing marimo window (class is chrome-localhost__-Default)
hyprctl clients 2>&1 | grep -c "chrome-localhost__"
```
If count > 0, skip opening a new window — the existing one will auto-refresh when marimo restarts. Only open a new window if none exists:
```bash
sleep 3 && setsid chromium --app=http://localhost:2718 >/dev/null 2>&1 &
```
`setsid` decouples it. Hyprland rules in `~/.config/hypr/windows.conf` send `chrome-localhost__*` windows to **workspace 9** with `no_initial_focus`. **Do NOT auto-focus.** Just notify: "Notebook is running at http://localhost:2718 (workspace 9)"

**Restart after edits:**
```bash
pkill -f "marimo run notebook.py"; sleep 1
marimo run notebook.py --headless --port 2718 &
```

**Port conventions:** 2718 (e) for exploration, 3141 (pi) for paper figures.

**Edit mode** (user sees code, Claude edits live): `marimo edit notebook.py --watch`

## On Completion: Verify Before Telling User

**Use `marimo export html --sandbox` as the primary verification tool.** It actually executes every cell and reports errors with tracebacks — much more reliable than checking `marimo run` logs. Use subagents freely here: spawn one to run the export while you do other work.

1. Run `marimo export html notebook.py --sandbox -o /tmp/test.html 2>&1` and check for errors
2. Fix any `MarimoExceptionRaisedError` or `critical[multiple-definitions]` errors
3. Re-export until clean (zero errors in stderr)
4. Start headless: `marimo run notebook.py --headless --port 2718 &`
5. Open browser window
6. If `--chrome` is available, screenshot localhost to verify dark theme renders and plots display
7. Only tell user it's ready once verified

## Project Setup

```
project/
├── app.py               # main marimo notebook
├── notebooks/           # additional notebooks if needed
├── src/                 # reusable computation modules (imported by notebooks)
├── figures/             # exported figures for paper (PNG/PDF)
├── paper.md             # the paper/writeup
└── CLAUDE.md            # project-specific instructions
```

### Separation of Concerns

**Keep heavy computation out of notebook cells.** Notebooks are for narrative + visualization; complex logic belongs in `src/` as importable modules. marimo's hot-reloading picks up `src/` changes automatically. This lets Claude iterate on visualization without re-running computation.

**When to keep computation in the notebook:** Quick one-liners, exploratory transforms you're still iterating on, or when the computation IS the pedagogical point.

## Narrative Structure

**A notebook should tell a story, not dump code.** Structure varies by purpose:

### Exploration (for yourself)
Loose structure is fine — the point is speed. But still:
- Start with a "what am I investigating" cell
- End with a "what did I find" cell
- Generate diagnostic plots early — your trained eye catches data issues faster than statistical tests

### Communication / Paper Supplement
Follow the narrative arc:
1. **Setup** — What question are we answering? What data/methods? (Define jargon on first use)
2. **Show the data** — Before any transformation, show what the raw data looks like (shape, dtypes, a few representative samples). This builds trust.
3. **Analysis** — One logical step per cell. Document the *why*, not the *what* — the code shows what, prose explains reasoning.
4. **Findings** — Figures + captions should convey 80% of the message on their own (the "80/20 test")
5. **Discussion** — What does this mean? What are the limitations?

### Teaching / Learning
When the notebook's goal is to build understanding — whether for the user themselves or for others.
1. **Motivation** — Why should you care about this? A concrete problem or surprising fact.
2. **Simple case first** — Start with the simplest non-trivial example. Get the intuition right before generalizing.
3. **Interactive exploration** — Sliders/controls so the reader can poke at parameters and see what happens. Each interactive element should have a clear learning objective, not just be decorative.
4. **Build complexity gradually** — Each cell adds one idea. Don't jump from "here's a dot product" to "here's attention."
5. **Show code when it IS the lesson** — Set `hide_code=False` for cells where understanding the implementation matters. Comment these cells well.
6. **Key takeaways** — `mo.callout()` after each major section to crystallize the insight.

The distill.pub gold standard: every visualization earns its place by building intuition that text alone can't. If a figure doesn't change how you think about the concept, cut it.

### Reproducibility Notes (all non-exploration purposes)
- Pin all dependencies in the `# /// script` block with versions
- Document data provenance (where does input come from?)
- Use `mo.stop()` to gate expensive cells behind a run button — prevents accidental re-execution

## Variable Naming Rules

**Critical — the #1 source of errors.** Variables must be unique across cells OR prefixed with underscore.

**Underscore-prefix everything that doesn't need to be shared between cells:**
- `fig` / `ax` → `_fig` / `_ax` (every plot cell creates one)
- `choice` / `mode` → `_choice` / `_mode` (every cell reading a dropdown)
- Loop variables: `_i`, `_label`, `_item`, `_name`, `_color`
- Intermediate results: `_output`, `_result`, `_temp`

**Only leave un-prefixed:** variables that other cells need to import (data, UI elements, computed results).

## Visual Design

**Always dark mode.** Set `theme = "dark"` in `# /// script` header AND `pio.templates.default = "plotly_dark"` for plotly. For matplotlib: `plt.style.use('dark_background')`.

**Color palette (Tailwind -300 shades — soft on dark backgrounds):**
- `#7dd3fc` sky-300 (primary blue)
- `#fcd34d` amber-300 (secondary)
- `#6ee7b7` emerald-300 (green)
- `#fca5a5` red-300 (accent/markers)
- `#94a3b8` slate-400 (muted/reference lines)
- `#c4b5fd` violet-300 (purple)
- `#5eead4` teal-300

For fill regions, use very low alpha: `rgba(125, 211, 252, 0.08)`

**Do NOT use saturated colors** like `#2563eb`, `#dc2626`, `#10b981` — harsh on dark backgrounds.

**Typography:** Title 14-16, axis labels 12, ticks default (10).

**Figure sizes:** Full width `height=420-500`, half width `height=400`. Use `width="medium"` in `marimo.App()`.

**Code visibility:** Default `hide_code=True` on all cells. Only show code (`hide_code=False`) when the implementation IS the point — e.g., teaching how an algorithm works.

## Figure Export

- Plotly: `_fig.write_image("figures/name.png", scale=2)` (retina)
- Matplotlib: `dpi=150, bbox_inches='tight', facecolor='#1a1a2e', edgecolor='none'`
- Reference in paper: `![Figure 1: Description](figures/name.png)`

## Evaluation Loop

**After completing a notebook (not exploration), spawn an evaluation subagent** to review before presenting to user.

**When to run:** New notebook, substantial edits, before sharing/exporting. **Skip for:** pure exploration, minor fixes, debugging iterations.

Spawn with `Task` tool, `subagent_type="Explore"`:

```
Review the marimo notebook at [path]. Its purpose is [purpose] for [audience]. Read the full .py file and evaluate:

**Self-Containment:** Could someone understand without external context? Jargon defined on first use?

**Figure Sufficiency (80/20 test):** Could someone get main findings from figures + captions alone? Does each figure have a clear point? Missing obvious visualizations? Is there a "what does the data look like" printout early on?

**Plot Quality:** Axes labeled with units? Legends/titles informative? Color scheme distinguishable? Chartjunk?

**Prose Quality — flag these:** Hedging ("It's worth noting"), empty superlatives ("remarkably", "elegant"), unnecessary qualifiers ("very", "quite"), throat-clearing ("Let's explore", "Now we can see"), over-explaining the obvious.

**Structure:** Clear narrative arc? Logical cell order? Unnecessary repetition?

**Purpose-Specific:**
- Communication: Self-contained narrative? Every interactive element deepens understanding (distill.pub test)?
- Teaching/Learning: Code-visible cells well-commented? Interactive controls have learning objectives? Progression from simple to complex?
- Paper supplement: Dependencies pinned? Data provenance documented? Re-runnable from scratch?

Output: Specific issues with cell references. Cite evidence, not general impressions.
```

After evaluation: fix flagged issues, cut (don't reword) flagged prose, re-run to verify.

## LaTeX in Marimo (KaTeX Gotchas)

Marimo uses **KaTeX** (not MathJax). Its markdown parser runs **before** KaTeX, so markdown syntax inside `$$...$$` blocks can break math rendering silently.

**Critical rules for display math:**

- **Keep `$$...$$` on a single line** whenever possible. This is the safest approach.
- **Never start a continuation line with `+`, `-`, or `*`** — markdown parses these as list items before KaTeX sees them. `$$a\n+ b$$` → the `+ b` becomes `<li>b</li>`.
- **Never indent continuation lines 4+ spaces** — markdown treats this as a code block.
- **Separate consecutive `$$` blocks with a blank line** — back-to-back `$$...$$\n$$...$$` breaks the second block.
- For complex multi-line equations, use `\begin{aligned}...\end{aligned}` inside a single-line `$$`:
  ```
  $$\begin{aligned} f(x) &= a \\ &\quad + b \end{aligned}$$
  ```

**Other KaTeX notes:**
- Always use `r"""..."""` (raw strings) for markdown cells with LaTeX. Without `r`, `\f` → formfeed, `\b` → backspace, `\t` → tab.
- f-strings with LaTeX: use `\\Delta` (not raw) and `{{` / `}}` for literal braces.
- `\boxed`, `\mathbb`, `\text`, `\bigl`/`\bigr` all work. `\align` does NOT — use `aligned`.
- `\label`, `\eqref`, `\ref` are not supported (no cross-references).

## UI Element API Gotchas

**`mo.ui.radio(options=dict)`**: Keys are **display labels**, values are what **`.value` returns**.
```python
# CORRECT — .value returns "general"
mo.ui.radio(options={"General (4 params)": "general", "Diagonal": "diagonal"}, value="General (4 params)")

# WRONG — .value returns "General (4 params)", not "general"
mo.ui.radio(options={"general": "General (4 params)", "diagonal": "Diagonal"}, value="general")
```
Same pattern applies to `mo.ui.dropdown`. The `value` parameter in the constructor must match a **key** (display label).

## Troubleshooting

- **"Variable defined in multiple cells"** → Underscore-prefix: `fig` → `_fig`. Most common error. Prefix aggressively.
- **`'NoneType' has no attribute 'value'`** → A UI element is `None`. Often caused by conditional slider creation where some branches set sliders to `None`, combined with a radio/dropdown dict being swapped (see UI Element API above).
- **LaTeX showing as raw text or list items** → Multi-line `$$` block with `+`/`-`/`*` at line start. See LaTeX section above.
- **"An internal error occurred"** → Usually a Python runtime error, not LaTeX. Run `marimo export html --sandbox` to get the actual traceback.
- **Figure not updating** → Check cell returns `mo.ui.plotly(_fig)` not `plt.show()`. Check `--watch` flag.
- **Import errors** → Add to `# /// script` dependencies block. marimo auto-installs on first run.
