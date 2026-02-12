# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "marimo",
#     "numpy",
#     "plotly",
# ]
# [tool.marimo.display]
# theme = "dark"
# ///

import marimo

__generated_with = "0.19.7"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def imports():
    import marimo as mo
    import numpy as np
    import plotly.graph_objects as go
    import plotly.io as pio
    from plotly.subplots import make_subplots

    pio.templates.default = "plotly_dark"

    # -- Gentle dark-mode palette --
    BLUE = "#7dd3fc"      # sky-300
    AMBER = "#fcd34d"     # amber-300
    GREEN = "#6ee7b7"     # emerald-300
    RED = "#fca5a5"       # red-300
    SLATE = "#94a3b8"     # slate-400
    PURPLE = "#c4b5fd"    # violet-300
    TEAL = "#5eead4"      # teal-300
    BH_FILL = "rgba(125, 211, 252, 0.08)"  # subtle blue region fill

    return AMBER, BH_FILL, BLUE, GREEN, PURPLE, RED, SLATE, TEAL, go, make_subplots, mo, np


@app.cell(hide_code=True)
def title(mo):
    mo.md(r"""
    # Bet-Hedging in Fluctuating Environments
    ## The Bergstrom–Lachmann Long-Run Fitness Model

    *An interactive exploration of why organisms diversify phenotypes,
    and how information theory connects to evolutionary fitness.*

    ---

    **Key references:**

    - Bergstrom & Lachmann (2004), "Shannon information and biological fitness"
    - Donaldson-Matasci, Lachmann & Bergstrom (2008), "Phenotypic diversity as an adaptation to environmental uncertainty"
    - Donaldson-Matasci, Bergstrom & Lachmann (2010), "The fitness value of information"
    """)
    return


@app.cell(hide_code=True)
def theory_setup(mo):
    mo.md(r"""
    ## 1. The Setup

    Consider an organism living in a **fluctuating environment** that switches
    between two states each generation:

    | | **Environment 1** (prob $p$) | **Environment 2** (prob $1-p$) |
    |---|---|---|
    | **Phenotype 1** (prob $x$) | $w_{11}$ | $w_{12}$ |
    | **Phenotype 2** (prob $1-x$) | $w_{21}$ | $w_{22}$ |

    **Assumptions:**

    - Each generation, the environment is drawn **i.i.d.** with probability $p$ for env 1.
    - A **genotype** produces phenotype 1 with probability $x$ and phenotype 2 with
      probability $1-x$ (stochastic phenotype switching / "bet-hedging").
    - Each phenotype is **matched** to one environment:
      $w_{11} > w_{21}$ (phenotype 1 is better in env 1) and $w_{22} > w_{12}$
      (phenotype 2 is better in env 2).
    - All fitness values $w_{ij} > 0$ (every phenotype has *some* fitness everywhere).

    **The question:** What mixing probability $x^*$ maximizes long-run fitness?
    """)
    return


@app.cell(hide_code=True)
def theory_arithmetic_vs_geometric(mo):
    mo.md(r"""
    ## 2. Arithmetic vs. Geometric Mean Fitness

    ### The Wrong Answer: Arithmetic Mean

    In a single generation, the expected fitness of the population is:

    $$\mathbb{E}[W] = p\bigl[x\, w_{11} + (1-x)\, w_{12}\bigr] + (1-p)\bigl[x\, w_{21} + (1-x)\, w_{22}\bigr]$$

    This is **linear in $x$**, so maximizing it always gives a **pure strategy**
    ($x=0$ or $x=1$). Arithmetic mean ignores the cost of variance — a strategy
    that's great on average can still go extinct from one bad generation.

    ### The Right Answer: Geometric Mean (Long-Run Growth Rate)

    After $N$ generations, population size is a **product** of per-generation fitnesses:

    $$\text{Pop}_N \sim \prod_{t=1}^{N} W_t$$

    By the law of large numbers, $\frac{1}{N}\log(\text{Pop}_N) \to \mathbb{E}[\log W]$.
    So the long-run exponential growth rate is:

    $$\boxed{g(x) = p \log\bigl[x\, w_{11} + (1-x)\, w_{12}\bigr] + (1-p) \log\bigl[x\, w_{21} + (1-x)\, w_{22}\bigr]}$$

    This is a **strictly concave** function of $x$ (log is concave, weighted sum
    of concave functions is concave). Unlike the arithmetic mean, it can have an
    **interior maximum** — a mixed strategy where $0 < x^* < 1$.

    > **Key insight:** Natural selection maximizes geometric mean fitness, not
    > arithmetic mean. This is mathematically identical to the **Kelly criterion**
    > in gambling / portfolio theory.

    *Caveat: This relies on* ***i.i.d. environments*** *— each generation drawn
    independently. With autocorrelated environments (realistic for most organisms),
    the optimal strategy can differ from the static geometric-mean maximizer.
    The 2-phenotype, 2-environment setup is also a toy model; qualitative insights
    (mixing can beat pure strategies) generalize, but the specific phase-transition
    structure and closed-form solutions do not.*
    """)
    return


@app.cell(hide_code=True)
def theory_phase_transition(mo):
    mo.md(r"""
    ## 3. The Phase Transition

    ### First-Order Condition

    Setting $g'(x) = 0$:

    $$\frac{p(w_{11} - w_{12})}{x\, w_{11} + (1-x)\, w_{12}}
    = \frac{(1-p)(w_{22} - w_{21})}{x\, w_{21} + (1-x)\, w_{22}}$$

    This has a unique solution $x^* \in (0,1)$ **only when** the boundary
    derivatives have opposite signs.

    ### Critical Thresholds

    Define:
    - $a = w_{11} - w_{12} > 0$ (advantage of phenotype 1 in env 1)
    - $b = w_{22} - w_{21} > 0$ (advantage of phenotype 2 in env 2)
    - $\Delta = w_{11} w_{22} - w_{12} w_{21}$ (determinant of fitness matrix)

    The **critical probabilities** are:

    $$\boxed{p^{-} = \frac{w_{12}\, b}{\Delta}, \qquad
    p^{+} = \frac{w_{11}\, b}{\Delta}}$$

    ### Three Regimes

    | Region | Optimal Strategy | Interpretation |
    |---|---|---|
    | $p < p^{-}$ | $x^* = 0$ (pure phenotype 2) | Env 2 dominates |
    | $p^{-} < p < p^{+}$ | $0 < x^* < 1$ (**bet-hedging**) | Diversification pays |
    | $p > p^{+}$ | $x^* = 1$ (pure phenotype 1) | Env 1 dominates |

    The transition is **continuous** (second-order): $x^*$ smoothly departs from
    the boundary as $p$ crosses a critical threshold.

    ### Special Case: Diagonal Fitness (Kelly Criterion)

    When mismatched phenotypes have zero fitness ($w_{12} = w_{21} = 0$):

    $$g(x) = p\log(x\, w_{11}) + (1-p)\log((1-x)\, w_{22})$$

    Optimal: $x^* = p$ (**proportional betting**), and:

    $$g^* = p\log w_{11} + (1-p)\log w_{22} + p\log p + (1-p)\log(1-p)$$

    $$= p\log w_{11} + (1-p)\log w_{22} - H(p)$$

    where $H(p)$ is the **Shannon entropy** of the environment. The entropy of
    environmental uncertainty is directly subtracted from fitness!

    *This clean decomposition is* ***specific to the fatal-mismatch case***
    *($w_{12}=w_{21}=0$). When mismatched phenotypes retain partial fitness
    (the general model above), the relationship between entropy and fitness
    loss is no longer an exact equality. The organism can partially buffer
    against the wrong environment, weakening the entropy penalty.*
    """)
    return


@app.cell(hide_code=True)
def theory_cue(mo):
    mo.md(r"""
    ## 4. Environmental Cues and the Value of Information

    What if the organism can observe a **cue** $c$ (imperfect signal about the
    environment) before choosing its phenotype?

    With signal, the strategy becomes $x(\phi \mid c)$ — phenotype probability
    conditioned on the observed cue. The optimal growth rate with the cue is:

    $$g_{\text{cue}} = \sum_c p(c) \sum_e p(e|c) \log\!\Bigl[\sum_\phi x(\phi|c)\, w_{\phi,e}\Bigr]$$

    **Theorem (Donaldson-Matasci, Bergstrom & Lachmann, 2010):**
    When proportional betting is feasible (diagonal fitness), the **fitness value
    of information** equals the **mutual information** between cue and environment:

    $$\boxed{\Delta g = g_{\text{cue}}^* - g_{\text{no\,cue}}^* = I(E; C)}$$

    where $I(E;C) = H(E) - H(E|C)$.

    In general: $\Delta g \leq I(E;C)$, with equality when the organism can fully
    exploit the signal (proportional betting).

    > **Deep connection:** In the diagonal (fatal-mismatch) case, a bit of
    > information about the environment is worth exactly one bit of fitness
    > (in log₂ units). This links Shannon's information theory directly to
    > Darwinian fitness — but the exact equality requires proportional betting
    > to be feasible, which needs zero-fitness mismatch entries.
    """)
    return


@app.cell(hide_code=True)
def controls_header(mo):
    mo.md("## 5. Interactive Exploration")
    return


@app.cell(hide_code=True)
def model_selector(mo):
    model_choice = mo.ui.radio(
        options={
            "General (4 fitness parameters)": "general",
            "Symmetric (w₁₁=w₂₂, w₁₂=w₂₁ — 2 parameters)": "symmetric",
            "Diagonal / Kelly (w₁₂=w₂₁=0 — 2 parameters)": "diagonal",
            "Normalized (w₁₁=w₂₂=1, vary off-diagonal — 2 parameters)": "normalized",
        },
        value="General (4 fitness parameters)",
        label="**Simplifying assumption:**",
    )
    model_choice
    return (model_choice,)


@app.cell(hide_code=True)
def sliders(mo, model_choice):
    _choice = model_choice.value

    if _choice == "general":
        w11 = mo.ui.slider(0.01, 5.0, value=3.0, step=0.01, label="w₁₁ (phen 1, env 1)")
        w12 = mo.ui.slider(0.01, 5.0, value=0.2, step=0.01, label="w₁₂ (phen 1, env 2)")
        w21 = mo.ui.slider(0.01, 5.0, value=0.1, step=0.01, label="w₂₁ (phen 2, env 1)")
        w22 = mo.ui.slider(0.01, 5.0, value=1.8, step=0.01, label="w₂₂ (phen 2, env 2)")
        _controls = mo.vstack([
            mo.md("**Fitness payoffs:**"),
            mo.hstack([w11, w12], justify="start", gap=2),
            mo.hstack([w21, w22], justify="start", gap=2),
        ])
    elif _choice == "symmetric":
        w11 = mo.ui.slider(0.1, 5.0, value=2.0, step=0.01, label="w_match (matched phen-env)")
        w12 = mo.ui.slider(0.01, 4.99, value=0.5, step=0.01, label="w_mismatch (mismatched)")
        w21 = w12
        w22 = w11
        _controls = mo.vstack([
            mo.md("**Symmetric fitness** ($w_{11}=w_{22}$, $w_{12}=w_{21}$):"),
            mo.hstack([w11, w12], justify="start", gap=2),
        ])
    elif _choice == "diagonal":
        w11 = mo.ui.slider(0.1, 5.0, value=2.0, step=0.01, label="w₁₁ (phen 1 in env 1)")
        w22 = mo.ui.slider(0.1, 5.0, value=1.5, step=0.01, label="w₂₂ (phen 2 in env 2)")
        w12 = None
        w21 = None
        _controls = mo.vstack([
            mo.md("**Diagonal fitness** ($w_{12}=w_{21}=0$, Kelly criterion):"),
            mo.hstack([w11, w22], justify="start", gap=2),
        ])
    else:  # normalized
        w12 = mo.ui.slider(0.01, 0.99, value=0.3, step=0.01, label="w₁₂ (phen 1, env 2)")
        w21 = mo.ui.slider(0.01, 0.99, value=0.2, step=0.01, label="w₂₁ (phen 2, env 1)")
        w11 = None
        w22 = None
        _controls = mo.vstack([
            mo.md("**Normalized fitness** ($w_{11}=w_{22}=1$, vary off-diagonal):"),
            mo.hstack([w12, w21], justify="start", gap=2),
        ])

    p_slider = mo.ui.slider(0.01, 0.99, value=0.5, step=0.01, label="p (prob of env 1)")

    mo.vstack([_controls, mo.md("**Environment probability:**"), p_slider])
    return p_slider, w11, w12, w21, w22


@app.cell(hide_code=True)
def compute_model(model_choice, np, p_slider, w11, w12, w21, w22):
    _choice = model_choice.value
    p = p_slider.value

    # Extract fitness values based on model
    if _choice == "diagonal":
        W11 = w11.value
        W12 = 1e-10  # effectively zero, avoids log(0)
        W21 = 1e-10
        W22 = w22.value
    elif _choice == "normalized":
        W11 = 1.0
        W12 = w12.value
        W21 = w21.value
        W22 = 1.0
    else:
        W11 = w11.value
        W12 = w12.value
        W21 = w21.value
        W22 = w22.value

    matched = (W11 > W21) and (W22 > W12)

    x = np.linspace(0.001, 0.999, 500)

    W_env1 = x * W11 + (1 - x) * W12
    W_env2 = x * W21 + (1 - x) * W22

    E_W = p * W_env1 + (1 - p) * W_env2
    g = p * np.log(W_env1) + (1 - p) * np.log(W_env2)

    a = W11 - W12
    b = W22 - W21
    Delta = W11 * W22 - W12 * W21

    if _choice == "diagonal":
        x_opt = p
        p_minus = 0.0
        p_plus = 1.0
    elif abs(Delta) < 1e-12:
        x_opt = 0.5
        p_minus = 0.0
        p_plus = 1.0
    else:
        p_minus = W12 * b / Delta
        p_plus = W11 * b / Delta
        if p < p_minus:
            x_opt = 0.0
        elif p > p_plus:
            x_opt = 1.0
        else:
            lhs_const = p * a * W22 - (1 - p) * b * W12
            lhs_coeff = p * a * (W21 - W22) - (1 - p) * b * (W11 - W12)
            if abs(lhs_coeff) > 1e-12:
                x_opt = float(np.clip(-lhs_const / lhs_coeff, 0.0, 1.0))
            else:
                x_opt = 0.5

    # Phase diagram curves
    p_range = np.linspace(0.001, 0.999, 500)
    x_opt_curve = np.zeros_like(p_range)

    if _choice == "diagonal":
        x_opt_curve = p_range.copy()
    elif abs(Delta) < 1e-12:
        x_opt_curve[:] = 0.5
    else:
        for _i, _pi in enumerate(p_range):
            if _pi < p_minus:
                x_opt_curve[_i] = 0.0
            elif _pi > p_plus:
                x_opt_curve[_i] = 1.0
            else:
                _lc = _pi * a * W22 - (1 - _pi) * b * W12
                _lk = _pi * a * (W21 - W22) - (1 - _pi) * b * (W11 - W12)
                if abs(_lk) > 1e-12:
                    x_opt_curve[_i] = np.clip(-_lc / _lk, 0.0, 1.0)
                else:
                    x_opt_curve[_i] = 0.5

    # Optimal growth rate curve
    g_opt_curve = np.zeros_like(p_range)
    for _i, _pi in enumerate(p_range):
        _xi = x_opt_curve[_i]
        _we1 = max(_xi * W11 + (1 - _xi) * W12, 1e-30)
        _we2 = max(_xi * W21 + (1 - _xi) * W22, 1e-30)
        g_opt_curve[_i] = _pi * np.log(_we1) + (1 - _pi) * np.log(_we2)

    # Pure strategy growth rates
    g_pure1 = p_range * np.log(W11) + (1 - p_range) * np.log(max(W21, 1e-30))
    g_pure2 = p_range * np.log(max(W12, 1e-30)) + (1 - p_range) * np.log(W22)

    return (
        Delta, E_W, W11, W12, W21, W22,
        g, g_opt_curve, g_pure1, g_pure2,
        matched, p, p_minus, p_plus, p_range,
        x, x_opt, x_opt_curve,
    )


@app.cell(hide_code=True)
def status_display(Delta, W11, W12, W21, W22, matched, mo, model_choice, p, p_minus, p_plus, x_opt):
    _choice = model_choice.value

    if not matched:
        _output = mo.callout(
            mo.md(
                f"The matching constraint is violated ($w_{{11}} > w_{{21}}$ and "
                f"$w_{{22}} > w_{{12}}$). The model assumes each phenotype is adapted to one environment."
            ),
            kind="warn",
        )
    else:
        if _choice == "diagonal":
            regime = "**Proportional betting** (Kelly)"
            formula = f"$x^* = p = {p:.2f}$"
        elif p < p_minus:
            regime = "**Pure phenotype 2** ($x^*=0$)"
            formula = f"$p = {p:.2f} < p^- = {p_minus:.3f}$"
        elif p > p_plus:
            regime = "**Pure phenotype 1** ($x^*=1$)"
            formula = f"$p = {p:.2f} > p^+ = {p_plus:.3f}$"
        else:
            regime = "**Bet-hedging** (mixed strategy)"
            formula = f"$p^- = {p_minus:.3f} < p = {p:.2f} < p^+ = {p_plus:.3f}$"

        _output = mo.md(f"""
### Current State

| Parameter | Value |
|---|---|
| Fitness matrix | $w_{{11}}={W11:.2f}$, $w_{{12}}={W12:.2f}$, $w_{{21}}={W21:.2f}$, $w_{{22}}={W22:.2f}$ |
| Determinant $\\Delta$ | ${Delta:.3f}$ |
| Critical thresholds | $p^- = {p_minus:.3f}$, $p^+ = {p_plus:.3f}$ |
| Current regime | {regime} |
| Optimal strategy | $x^* = {x_opt:.3f}$ &nbsp; ({formula}) |
""")
    _output
    return


@app.cell(hide_code=True)
def plot_phase_diagram(BLUE, BH_FILL, RED, SLATE, go, mo, model_choice, np, p, p_minus, p_plus, p_range, x_opt, x_opt_curve):
    _choice = model_choice.value
    _fig = go.Figure()

    if _choice !="diagonal" and p_minus < p_plus:
        _fig.add_vrect(
            x0=max(p_minus, 0), x1=min(p_plus, 1),
            fillcolor=BH_FILL, line_width=0,
            annotation_text="bet-hedging", annotation_position="top",
            annotation_font_color=SLATE,
        )

    _fig.add_trace(go.Scatter(
        x=p_range, y=x_opt_curve,
        mode="lines", name="x*(p)",
        line=dict(color=BLUE, width=3),
    ))

    _fig.add_trace(go.Scatter(
        x=[p], y=[x_opt],
        mode="markers", name=f"current (p={p:.2f})",
        marker=dict(color=RED, size=12, symbol="circle"),
    ))

    if _choice !="diagonal":
        if 0 < p_minus < 1:
            _fig.add_vline(x=p_minus, line_dash="dash", line_color=SLATE,
                          annotation_text=f"p\u207b={p_minus:.3f}",
                          annotation_font_color=SLATE)
        if 0 < p_plus < 1:
            _fig.add_vline(x=p_plus, line_dash="dash", line_color=SLATE,
                          annotation_text=f"p\u207a={p_plus:.3f}",
                          annotation_font_color=SLATE)
    else:
        _fig.add_trace(go.Scatter(
            x=[0, 1], y=[0, 1],
            mode="lines", name="x=p (Kelly)",
            line=dict(color=SLATE, width=1, dash="dot"),
        ))

    _fig.update_layout(
        title="Phase Diagram: Optimal Strategy x*(p)",
        xaxis_title="p (probability of environment 1)",
        yaxis_title="x* (probability of phenotype 1)",
        xaxis=dict(range=[0, 1]),
        yaxis=dict(range=[-0.05, 1.05]),
        height=420,
    )

    mo.ui.plotly(_fig)
    return


@app.cell(hide_code=True)
def plot_fitness_landscape(AMBER, BLUE, RED, go, make_subplots, mo, np, p, x, E_W, g, x_opt):
    _fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=[
            "Arithmetic Mean E[W] (linear in x)",
            "Log Growth Rate g(x) = E[log W]  (concave in x)",
        ],
        horizontal_spacing=0.12,
    )

    # Left: Arithmetic mean
    _fig.add_trace(go.Scatter(
        x=x, y=E_W, mode="lines", name="E[W]",
        line=dict(color=AMBER, width=2),
    ), row=1, col=1)

    _ew_opt = np.interp(x_opt, x, E_W)
    _fig.add_trace(go.Scatter(
        x=[x_opt], y=[_ew_opt],
        mode="markers", name="x* (geo. optimal)",
        marker=dict(color=RED, size=10, symbol="diamond"),
        showlegend=False,
    ), row=1, col=1)

    _x_arith = x[np.argmax(E_W)]
    _fig.add_trace(go.Scatter(
        x=[_x_arith], y=[np.max(E_W)],
        mode="markers", name="arith. optimal",
        marker=dict(color=AMBER, size=10, symbol="star"),
    ), row=1, col=1)

    # Right: Log growth rate
    _fig.add_trace(go.Scatter(
        x=x, y=g, mode="lines", name="g(x) = E[log W]",
        line=dict(color=BLUE, width=2),
    ), row=1, col=2)

    _g_opt = np.interp(x_opt, x, g)
    _fig.add_trace(go.Scatter(
        x=[x_opt], y=[_g_opt],
        mode="markers", name=f"x*={x_opt:.3f}",
        marker=dict(color=RED, size=12, symbol="circle"),
    ), row=1, col=2)

    _fig.update_xaxes(title_text="x (phenotype 1 probability)", range=[0, 1], row=1, col=1)
    _fig.update_xaxes(title_text="x (phenotype 1 probability)", range=[0, 1], row=1, col=2)
    _fig.update_yaxes(title_text="E[W]", row=1, col=1)
    _fig.update_yaxes(title_text="g(x)", row=1, col=2)

    _fig.update_layout(
        height=420,
        title_text=f"Fitness Landscapes at p = {p:.2f}",
        legend=dict(x=0.02, y=-0.15, orientation="h"),
    )

    mo.ui.plotly(_fig)
    return


@app.cell(hide_code=True)
def plot_growth_rate_comparison(AMBER, BH_FILL, BLUE, GREEN, RED, SLATE, go, mo, model_choice, np, p, p_minus, p_plus, p_range, g_opt_curve, g_pure1, g_pure2):
    _choice = model_choice.value
    _fig = go.Figure()

    if _choice !="diagonal" and p_minus < p_plus:
        _fig.add_vrect(
            x0=max(p_minus, 0), x1=min(p_plus, 1),
            fillcolor=BH_FILL, line_width=0,
        )

    _fig.add_trace(go.Scatter(
        x=p_range, y=g_pure1, mode="lines", name="Pure phen 1 (x=1)",
        line=dict(color=AMBER, width=1.5, dash="dash"),
    ))
    _fig.add_trace(go.Scatter(
        x=p_range, y=g_pure2, mode="lines", name="Pure phen 2 (x=0)",
        line=dict(color=GREEN, width=1.5, dash="dash"),
    ))
    _fig.add_trace(go.Scatter(
        x=p_range, y=g_opt_curve, mode="lines", name="Optimal g*(p)",
        line=dict(color=BLUE, width=3),
    ))

    _gi = np.interp(p, p_range, g_opt_curve)
    _fig.add_trace(go.Scatter(
        x=[p], y=[_gi],
        mode="markers", name=f"current p={p:.2f}",
        marker=dict(color=RED, size=12, symbol="circle"),
    ))

    _fig.update_layout(
        title="Long-Run Growth Rate: Optimal vs. Pure Strategies",
        xaxis_title="p (probability of environment 1)",
        yaxis_title="g*(p) = max_x E[log W]",
        height=420,
        legend=dict(x=0.02, y=0.02),
    )

    mo.ui.plotly(_fig)
    return


@app.cell(hide_code=True)
def plot_bet_hedging_advantage(BH_FILL, BLUE, PURPLE, RED, SLATE, go, mo, model_choice, np, p, p_minus, p_plus, p_range, g_opt_curve, g_pure1, g_pure2):
    _choice = model_choice.value
    _best_pure = np.maximum(g_pure1, g_pure2)
    _advantage = g_opt_curve - _best_pure

    _fig = go.Figure()

    # Shaded bet-hedging region
    if _choice != "diagonal" and p_minus < p_plus:
        _fig.add_vrect(
            x0=max(p_minus, 0), x1=min(p_plus, 1),
            fillcolor=BH_FILL, line_width=0,
        )

    _fig.add_trace(go.Scatter(
        x=p_range, y=_advantage, mode="lines", name="\u0394g (bet-hedging advantage)",
        line=dict(color=PURPLE, width=3),
        fill="tozeroy", fillcolor="rgba(196, 181, 253, 0.12)",
    ))

    _fig.add_hline(y=0, line_color=SLATE, line_width=1, line_dash="dot")

    # Current p marker
    _pi_idx = np.argmin(np.abs(p_range - p))
    _fig.add_trace(go.Scatter(
        x=[p], y=[_advantage[_pi_idx]],
        mode="markers", name=f"current (\u0394g={_advantage[_pi_idx]:.4f})",
        marker=dict(color=RED, size=12, symbol="circle"),
    ))

    # Peak advantage annotation
    _peak_idx = np.argmax(_advantage)
    if _advantage[_peak_idx] > 1e-6:
        _fig.add_trace(go.Scatter(
            x=[p_range[_peak_idx]], y=[_advantage[_peak_idx]],
            mode="markers+text", name=f"peak at p={p_range[_peak_idx]:.2f}",
            marker=dict(color=PURPLE, size=9, symbol="star"),
            text=[f"  peak \u0394g={_advantage[_peak_idx]:.4f}"],
            textposition="top right",
            textfont=dict(color=PURPLE, size=11),
        ))

    _fig.update_layout(
        title="Bet-Hedging Advantage: g*(mixed) \u2212 g*(best pure strategy)",
        xaxis_title="p (probability of environment 1)",
        yaxis_title="\u0394g (nats per generation)",
        xaxis=dict(range=[0, 1]),
        height=380,
        legend=dict(x=0.02, y=0.98),
    )

    mo.ui.plotly(_fig)
    return


@app.cell(hide_code=True)
def plot_phase_boundary(RED, SLATE, W11, W12, W21, W22, go, mo, np, p):
    _s_max = min(W11, W22) * 0.99
    _s_range = np.linspace(0.001, _s_max, 300)
    _p_minus_curve = np.zeros(len(_s_range))
    _p_plus_curve = np.zeros(len(_s_range))

    for _i, _s in enumerate(_s_range):
        _b = W22 - _s
        _det = W11 * W22 - _s * _s
        if abs(_det) < 1e-12:
            _p_minus_curve[_i] = 0.0
            _p_plus_curve[_i] = 1.0
        else:
            _p_minus_curve[_i] = np.clip(_s * _b / _det, 0, 1)
            _p_plus_curve[_i] = np.clip(W11 * _b / _det, 0, 1)

    _fig = go.Figure()

    _fig.add_trace(go.Scatter(
        x=np.concatenate([_p_minus_curve, np.zeros(len(_s_range))]),
        y=np.concatenate([_s_range, _s_range[::-1]]),
        fill="toself", fillcolor="rgba(110, 231, 183, 0.12)",
        line=dict(width=0), name="pure phen 2 (x*=0)",
    ))
    _fig.add_trace(go.Scatter(
        x=np.concatenate([_p_plus_curve, _p_minus_curve[::-1]]),
        y=np.concatenate([_s_range, _s_range[::-1]]),
        fill="toself", fillcolor="rgba(125, 211, 252, 0.15)",
        line=dict(width=0), name="bet-hedging (0 < x* < 1)",
    ))
    _fig.add_trace(go.Scatter(
        x=np.concatenate([np.ones(len(_s_range)), _p_plus_curve[::-1]]),
        y=np.concatenate([_s_range, _s_range[::-1]]),
        fill="toself", fillcolor="rgba(252, 211, 77, 0.12)",
        line=dict(width=0), name="pure phen 1 (x*=1)",
    ))

    _fig.add_trace(go.Scatter(
        x=_p_minus_curve, y=_s_range,
        mode="lines", name="p\u207b(s)",
        line=dict(color=SLATE, width=2),
    ))
    _fig.add_trace(go.Scatter(
        x=_p_plus_curve, y=_s_range,
        mode="lines", name="p\u207a(s)",
        line=dict(color=SLATE, width=2),
    ))

    _s_current = np.sqrt(max(W12, 1e-10) * max(W21, 1e-10))
    if _s_current < _s_max:
        _fig.add_trace(go.Scatter(
            x=[p], y=[_s_current],
            mode="markers", name=f"current (p={p:.2f}, s\u2248{_s_current:.2f})",
            marker=dict(color=RED, size=14, symbol="circle",
                        line=dict(color="white", width=1.5)),
        ))
        _fig.add_hline(y=_s_current, line_dash="dot", line_color=RED, line_width=1)

    _fig.update_layout(
        title=f"Phase Boundary vs. Mismatch Severity (w\u2081\u2081={W11:.1f}, w\u2082\u2082={W22:.1f})",
        xaxis_title="p (probability of environment 1)",
        yaxis_title="s (symmetric mismatch: w\u2081\u2082 = w\u2082\u2081 = s)",
        xaxis=dict(range=[0, 1]),
        yaxis=dict(range=[0, _s_max]),
        height=450,
        legend=dict(x=0.02, y=0.98),
    )

    mo.ui.plotly(_fig)
    return


@app.cell(hide_code=True)
def plot_geometric_mean(AMBER, BH_FILL, BLUE, GREEN, RED, go, mo, model_choice, np, p, p_minus, p_plus, p_range, g_opt_curve, g_pure1, g_pure2):
    _choice = model_choice.value
    _fig = go.Figure()

    if _choice !="diagonal" and p_minus < p_plus:
        _fig.add_vrect(
            x0=max(p_minus, 0), x1=min(p_plus, 1),
            fillcolor=BH_FILL, line_width=0,
        )

    _fig.add_trace(go.Scatter(
        x=p_range, y=np.exp(g_pure1), mode="lines", name="Pure phen 1 (x=1)",
        line=dict(color=AMBER, width=1.5, dash="dash"),
    ))
    _fig.add_trace(go.Scatter(
        x=p_range, y=np.exp(g_pure2), mode="lines", name="Pure phen 2 (x=0)",
        line=dict(color=GREEN, width=1.5, dash="dash"),
    ))
    _fig.add_trace(go.Scatter(
        x=p_range, y=np.exp(g_opt_curve), mode="lines", name="Optimal G*(p) = exp(g*)",
        line=dict(color=BLUE, width=3),
    ))

    _gi = np.interp(p, p_range, g_opt_curve)
    _fig.add_trace(go.Scatter(
        x=[p], y=[np.exp(_gi)],
        mode="markers", name=f"current p={p:.2f}",
        marker=dict(color=RED, size=12, symbol="circle"),
    ))

    _fig.update_layout(
        title="Geometric Mean Fitness G*(p) = exp(g*)",
        xaxis_title="p (probability of environment 1)",
        yaxis_title="G*(p)",
        height=420,
        legend=dict(x=0.02, y=0.98),
    )

    mo.ui.plotly(_fig)
    return


@app.cell(hide_code=True)
def plot_entropy_tax(AMBER, BLUE, RED, W11, W22, go, mo, model_choice, np, p, p_range, g_opt_curve):
    _g_perfect = p_range * np.log(W11) + (1 - p_range) * np.log(W22)
    _gap = _g_perfect - g_opt_curve
    _H_p = np.array([
        -_pi * np.log(_pi) - (1 - _pi) * np.log(1 - _pi)
        if 0 < _pi < 1 else 0.0
        for _pi in p_range
    ])

    _fig = go.Figure()

    _fig.add_trace(go.Scatter(
        x=p_range, y=_H_p, mode="lines",
        name="H(p) \u2014 Shannon entropy (max possible cost)",
        line=dict(color=AMBER, width=2, dash="dash"),
    ))
    _fig.add_trace(go.Scatter(
        x=p_range, y=_gap, mode="lines",
        name="g_perfect \u2212 g* (actual cost of uncertainty)",
        line=dict(color=BLUE, width=2.5),
        fill="tozeroy", fillcolor="rgba(125, 211, 252, 0.10)",
    ))

    _pi_idx = np.argmin(np.abs(p_range - p))
    _fig.add_trace(go.Scatter(
        x=[p], y=[_gap[_pi_idx]],
        mode="markers", name=f"current ({_gap[_pi_idx]:.4f} nats)",
        marker=dict(color=RED, size=12, symbol="circle"),
    ))

    _choice = model_choice.value
    if _choice == "diagonal":
        _subtitle = "= H(p) exactly (Kelly criterion)"
    else:
        _subtitle = "\u2264 H(p) (partial mismatch buffers uncertainty)"

    _fig.update_layout(
        title=f"Entropy Tax: Cost of Environmental Uncertainty  [{_subtitle}]",
        xaxis_title="p (probability of environment 1)",
        yaxis_title="nats per generation",
        xaxis=dict(range=[0, 1]),
        height=400,
        legend=dict(x=0.02, y=0.98),
    )

    mo.ui.plotly(_fig)
    return


@app.cell(hide_code=True)
def cue_section_header(mo):
    mo.md("""
    ## 6. Environmental Cues: The Value of Information

    When an organism can observe an imperfect signal before choosing its phenotype,
    information reduces environmental uncertainty and increases fitness.
    Below, we model a **binary cue** with tunable reliability.
    """)
    return


@app.cell(hide_code=True)
def cue_controls(mo):
    reliability = mo.ui.slider(
        0.5, 1.0, value=0.8, step=0.01,
        label="Cue reliability q (prob cue matches environment)",
    )
    mo.vstack([
        mo.md(r"""
**Binary cue model:** The organism sees cue $c \in \{1, 2\}$ before acting.
$P(c=e \mid e) = q$ (correct signal), $P(c \neq e \mid e) = 1-q$ (false signal).

- $q = 0.5$: cue is **useless** (no information)
- $q = 1.0$: cue is **perfect** (full information)
- Mutual information: $I(E;C) = H(E) - H(E|C)$
"""),
        reliability,
    ])
    return (reliability,)


@app.cell(hide_code=True)
def compute_cue(W11, W12, W21, W22, model_choice, np, p_range, reliability):
    q = reliability.value
    _choice = model_choice.value

    def _entropy(prob):
        if prob <= 0 or prob >= 1:
            return 0.0
        return -prob * np.log(prob) - (1 - prob) * np.log(1 - prob)

    def _compute_g_optimal(pi, w11, w12, w21, w22):
        """Optimal g for given environment probability — grid search."""
        _xs = np.linspace(0.001, 0.999, 1000)
        _we1 = _xs * w11 + (1 - _xs) * w12
        _we2 = _xs * w21 + (1 - _xs) * w22
        _gs = pi * np.log(np.maximum(_we1, 1e-30)) + (1 - pi) * np.log(np.maximum(_we2, 1e-30))
        return np.max(_gs)

    def _compute_g_with_cue(pi, w11, w12, w21, w22, q_val):
        _pc1 = pi * q_val + (1 - pi) * (1 - q_val)
        _pc2 = 1 - _pc1
        _g_total = 0.0
        for _pc, _pe1_given_c in [
            (_pc1, pi * q_val / _pc1 if _pc1 > 1e-12 else 0.5),
            (_pc2, pi * (1 - q_val) / _pc2 if _pc2 > 1e-12 else 0.5),
        ]:
            if _pc < 1e-12:
                continue
            _g_total += _pc * _compute_g_optimal(_pe1_given_c, w11, w12, w21, w22)
        return _g_total

    def _mutual_info_binary(pi, q_val):
        _pc1 = pi * q_val + (1 - pi) * (1 - q_val)
        _pc2 = 1 - _pc1
        _h_e_given_c = 0.0
        if _pc1 > 1e-12:
            _h_e_given_c += _pc1 * _entropy(pi * q_val / _pc1)
        if _pc2 > 1e-12:
            _h_e_given_c += _pc2 * _entropy(pi * (1 - q_val) / _pc2)
        return _entropy(pi) - _h_e_given_c

    g_no_cue = np.array([_compute_g_optimal(_pi, W11, W12, W21, W22) for _pi in p_range])
    g_with_cue = np.array([_compute_g_with_cue(_pi, W11, W12, W21, W22, q) for _pi in p_range])
    delta_g = g_with_cue - g_no_cue
    mutual_info = np.array([_mutual_info_binary(_pi, q) for _pi in p_range])

    return delta_g, g_no_cue, g_with_cue, mutual_info, q


@app.cell(hide_code=True)
def plot_cue_value(AMBER, BLUE, RED, SLATE, delta_g, g_no_cue, g_with_cue, go, make_subplots, mo, mutual_info, np, p, p_range, q):
    _fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=[
            "Growth Rate: With vs. Without Cue",
            f"Fitness Value of Information (q={q:.2f})",
        ],
        horizontal_spacing=0.12,
    )

    _fig.add_trace(go.Scatter(
        x=p_range, y=g_no_cue, mode="lines", name="g* (no cue)",
        line=dict(color=SLATE, width=2, dash="dash"),
    ), row=1, col=1)

    _fig.add_trace(go.Scatter(
        x=p_range, y=g_with_cue, mode="lines", name="g* (with cue)",
        line=dict(color=BLUE, width=2.5),
    ), row=1, col=1)

    _pi_idx = np.argmin(np.abs(p_range - p))
    _fig.add_trace(go.Scatter(
        x=[p, p], y=[g_no_cue[_pi_idx], g_with_cue[_pi_idx]],
        mode="markers+lines", name="info gain",
        marker=dict(color=RED, size=8),
        line=dict(color=RED, width=2),
    ), row=1, col=1)

    _fig.add_trace(go.Scatter(
        x=p_range, y=mutual_info, mode="lines", name="I(E;C) (mutual info)",
        line=dict(color=AMBER, width=2, dash="dash"),
    ), row=1, col=2)

    _fig.add_trace(go.Scatter(
        x=p_range, y=delta_g, mode="lines", name="\u0394g (fitness value)",
        line=dict(color=BLUE, width=2.5),
    ), row=1, col=2)

    _fig.add_trace(go.Scatter(
        x=np.concatenate([p_range, p_range[::-1]]),
        y=np.concatenate([mutual_info, delta_g[::-1]]),
        fill="toself",
        fillcolor="rgba(252, 211, 77, 0.08)",
        line=dict(width=0),
        name="info not exploitable",
    ), row=1, col=2)

    _fig.update_xaxes(title_text="p", range=[0, 1], row=1, col=1)
    _fig.update_xaxes(title_text="p", range=[0, 1], row=1, col=2)
    _fig.update_yaxes(title_text="g*(p)", row=1, col=1)
    _fig.update_yaxes(title_text="nats", row=1, col=2)

    _fig.update_layout(
        height=420,
        legend=dict(x=0.02, y=-0.15, orientation="h"),
    )

    mo.ui.plotly(_fig)
    return


@app.cell(hide_code=True)
def cue_interpretation(mo, model_choice, q):
    _choice = model_choice.value
    if _choice == "diagonal":
        _note = (
            "In the diagonal (Kelly) case, $\\Delta g = I(E;C)$ **exactly** — "
            "proportional betting fully exploits the signal."
        )
    else:
        _note = (
            "In the general case, $\\Delta g \\leq I(E;C)$ — the organism may not "
            "be able to fully exploit the information due to fitness matrix constraints."
        )

    mo.md(f"""
**Interpretation** (cue reliability $q = {q:.2f}$):

- The **blue curve** ($\\Delta g$) shows how much bet-hedging fitness improves
  with the cue. The **amber dashed curve** ($I(E;C)$) is the theoretical upper
  bound from information theory.
- {_note}
- The shaded region represents information that *exists* in the cue but
  *cannot be exploited* by the organism's strategy space.
""")
    return


@app.cell(hide_code=True)
def plot_entropy_decomposition(AMBER, BLUE, RED, SLATE, go, mo, mutual_info, np, p, p_range, q):
    # Compute H(E) for each p value
    _h_e = np.array([
        -_pi * np.log(_pi) - (1 - _pi) * np.log(1 - _pi)
        if 0 < _pi < 1 else 0.0
        for _pi in p_range
    ])
    _h_e_given_c = _h_e - mutual_info

    _fig = go.Figure()

    # H(E) — total environmental entropy
    _fig.add_trace(go.Scatter(
        x=p_range, y=_h_e, mode="lines", name="H(E) \u2014 total uncertainty",
        line=dict(color=AMBER, width=2.5),
    ))

    # H(E|C) — residual uncertainty after observing cue
    _fig.add_trace(go.Scatter(
        x=p_range, y=_h_e_given_c, mode="lines", name="H(E|C) \u2014 residual after cue",
        line=dict(color=SLATE, width=2, dash="dash"),
    ))

    # I(E;C) — mutual information (the gap)
    _fig.add_trace(go.Scatter(
        x=p_range, y=mutual_info, mode="lines", name="I(E;C) = H(E) \u2212 H(E|C)",
        line=dict(color=BLUE, width=2.5),
    ))

    # Shade the mutual information region (gap between H(E) and H(E|C))
    _fig.add_trace(go.Scatter(
        x=np.concatenate([p_range, p_range[::-1]]),
        y=np.concatenate([_h_e, _h_e_given_c[::-1]]),
        fill="toself", fillcolor="rgba(125, 211, 252, 0.10)",
        line=dict(width=0), name="information gained",
        showlegend=False,
    ))

    # Current p marker
    _pi_idx = np.argmin(np.abs(p_range - p))
    _fig.add_trace(go.Scatter(
        x=[p], y=[_h_e[_pi_idx]],
        mode="markers", showlegend=False,
        marker=dict(color=RED, size=10, symbol="diamond"),
    ))
    _fig.add_vline(x=p, line_dash="dot", line_color=RED, line_width=1)

    _fig.update_layout(
        title=f"Entropy Decomposition: H(E) = H(E|C) + I(E;C)  [q={q:.2f}]",
        xaxis_title="p (prob of environment 1)",
        yaxis_title="nats",
        xaxis=dict(range=[0, 1]),
        height=400,
        legend=dict(x=0.02, y=0.98),
    )

    mo.ui.plotly(_fig)
    return


@app.cell(hide_code=True)
def plot_cue_reliability_sweep(AMBER, BLUE, RED, W11, W12, W21, W22, go, mo, model_choice, np, p, reliability):
    _q_range = np.linspace(0.5, 1.0, 200)
    _q_current = reliability.value

    def _safe_entropy(_prob):
        if _prob <= 0 or _prob >= 1:
            return 0.0
        return -_prob * np.log(_prob) - (1 - _prob) * np.log(1 - _prob)

    def _g_optimal(_pi, _w11, _w12, _w21, _w22):
        _xs = np.linspace(0.001, 0.999, 1000)
        _we1 = _xs * _w11 + (1 - _xs) * _w12
        _we2 = _xs * _w21 + (1 - _xs) * _w22
        _gs = _pi * np.log(np.maximum(_we1, 1e-30)) + (1 - _pi) * np.log(np.maximum(_we2, 1e-30))
        return np.max(_gs)

    _g_no_cue = _g_optimal(p, W11, W12, W21, W22)
    _delta_g = np.zeros(len(_q_range))
    _mi = np.zeros(len(_q_range))

    for _i, _q in enumerate(_q_range):
        _pc1 = p * _q + (1 - p) * (1 - _q)
        _pc2 = 1 - _pc1

        _g_cue = 0.0
        if _pc1 > 1e-12:
            _g_cue += _pc1 * _g_optimal(p * _q / _pc1, W11, W12, W21, W22)
        if _pc2 > 1e-12:
            _g_cue += _pc2 * _g_optimal(p * (1 - _q) / _pc2, W11, W12, W21, W22)
        _delta_g[_i] = _g_cue - _g_no_cue

        _h_e_c = 0.0
        if _pc1 > 1e-12:
            _h_e_c += _pc1 * _safe_entropy(p * _q / _pc1)
        if _pc2 > 1e-12:
            _h_e_c += _pc2 * _safe_entropy(p * (1 - _q) / _pc2)
        _mi[_i] = _safe_entropy(p) - _h_e_c

    _fig = go.Figure()

    _fig.add_trace(go.Scatter(
        x=_q_range, y=_mi, mode="lines",
        name="I(E;C) \u2014 mutual information",
        line=dict(color=AMBER, width=2, dash="dash"),
    ))
    _fig.add_trace(go.Scatter(
        x=_q_range, y=_delta_g, mode="lines",
        name="\u0394g \u2014 fitness value of cue",
        line=dict(color=BLUE, width=2.5),
    ))
    _fig.add_trace(go.Scatter(
        x=np.concatenate([_q_range, _q_range[::-1]]),
        y=np.concatenate([_mi, _delta_g[::-1]]),
        fill="toself", fillcolor="rgba(252, 211, 77, 0.08)",
        line=dict(width=0), name="unexploitable information",
    ))

    _qi_idx = np.argmin(np.abs(_q_range - _q_current))
    _fig.add_trace(go.Scatter(
        x=[_q_current], y=[_delta_g[_qi_idx]],
        mode="markers", name=f"current q={_q_current:.2f}",
        marker=dict(color=RED, size=12, symbol="circle"),
    ))

    _choice = model_choice.value
    if _choice == "diagonal":
        _note = "\u0394g = I(E;C) exactly"
    else:
        _note = "\u0394g \u2264 I(E;C)"

    _fig.update_layout(
        title=f"Cue Quality vs. Fitness Gain at p={p:.2f}  [{_note}]",
        xaxis_title="q (cue reliability: P(cue matches env))",
        yaxis_title="nats per generation",
        xaxis=dict(range=[0.5, 1.0]),
        height=400,
        legend=dict(x=0.02, y=0.98),
    )

    mo.ui.plotly(_fig)
    return


@app.cell(hide_code=True)
def simulation_header(mo):
    mo.md("""
    ## 7. Population Simulation

    Watch how populations evolve over time under different strategies.
    The **geometric mean** optimizer (blue) consistently outperforms in the
    long run, even when the arithmetic mean optimizer (amber) has higher
    expected fitness per generation.
    """)
    return


@app.cell(hide_code=True)
def simulation_controls(mo):
    n_gen = mo.ui.slider(50, 2000, value=500, step=50, label="Number of generations")
    seed_slider = mo.ui.slider(0, 99, value=42, step=1, label="Random seed")
    mo.hstack([n_gen, seed_slider], justify="start", gap=2)
    return n_gen, seed_slider


@app.cell(hide_code=True)
def run_simulation(AMBER, BLUE, GREEN, RED, SLATE, E_W, W11, W12, W21, W22, go, mo, n_gen, np, p, seed_slider, x_opt):
    _rng = np.random.default_rng(seed_slider.value)
    _N = n_gen.value
    _envs = _rng.random(_N) < p

    _strategies = {
        f"Geo-optimal (x*={x_opt:.2f})": x_opt,
        "Pure phen 1 (x=1)": 1.0,
        "Pure phen 2 (x=0)": 0.0,
        "Naive 50/50 (x=0.5)": 0.5,
    }

    _x_arith = 1.0 if E_W[-1] > E_W[0] else 0.0
    if abs(_x_arith - x_opt) > 0.01:
        _strategies[f"Arith-optimal (x={_x_arith:.0f})"] = _x_arith

    _colors = [BLUE, AMBER, GREEN, SLATE, RED]

    _fig = go.Figure()

    for (_name, _xi), _color in zip(_strategies.items(), _colors):
        _w_per_gen = np.where(
            _envs,
            _xi * W11 + (1 - _xi) * W12,
            _xi * W21 + (1 - _xi) * W22,
        )
        _cum_log = np.cumsum(np.log(np.maximum(_w_per_gen, 1e-30)))

        _fig.add_trace(go.Scatter(
            x=np.arange(_N), y=_cum_log,
            mode="lines", name=_name,
            line=dict(color=_color, width=2.5 if "Geo" in _name else 1.5),
        ))

    _fig.update_layout(
        title=f"Population Trajectories (log scale) \u2014 {_N} generations, p={p:.2f}",
        xaxis_title="Generation",
        yaxis_title="Cumulative log fitness (\u2248 log population)",
        height=450,
        legend=dict(x=0.02, y=0.98),
    )

    mo.ui.plotly(_fig)
    return


@app.cell(hide_code=True)
def fan_chart_header(mo):
    mo.md(r"""
    ### Distribution of Outcomes

    A single trajectory can be lucky or unlucky. Below, **50 independent runs**
    show the *distribution* of population outcomes. The shaded bands are percentile
    envelopes — the geo-optimal strategy (blue) consistently dominates the best
    pure strategy (amber) in the long run, even though individual runs scatter widely.
    """)
    return


@app.cell(hide_code=True)
def run_fan_simulation(AMBER, BLUE, SLATE, W11, W12, W21, W22, go, mo, n_gen, np, p, seed_slider, x_opt):
    _rng = np.random.default_rng(seed_slider.value + 1000)
    _N = n_gen.value
    _n_runs = 50

    # Many environment sequences
    _all_envs = _rng.random((_n_runs, _N)) < p

    # Geo-optimal trajectories
    _w_geo = np.where(
        _all_envs,
        x_opt * W11 + (1 - x_opt) * W12,
        x_opt * W21 + (1 - x_opt) * W22,
    )
    _cum_geo = np.cumsum(np.log(np.maximum(_w_geo, 1e-30)), axis=1)

    # Best pure strategy
    _g1_est = p * np.log(max(W11, 1e-30)) + (1 - p) * np.log(max(W21, 1e-30))
    _g2_est = p * np.log(max(W12, 1e-30)) + (1 - p) * np.log(max(W22, 1e-30))
    _x_pure = 1.0 if _g1_est >= _g2_est else 0.0
    _pure_label = "phen 1" if _x_pure == 1.0 else "phen 2"

    _w_pure = np.where(
        _all_envs,
        _x_pure * W11 + (1 - _x_pure) * W12,
        _x_pure * W21 + (1 - _x_pure) * W22,
    )
    _cum_pure = np.cumsum(np.log(np.maximum(_w_pure, 1e-30)), axis=1)

    _gens = np.arange(_N)
    _fig = go.Figure()

    # --- Geo-optimal fan ---
    _gp10 = np.percentile(_cum_geo, 10, axis=0)
    _gp25 = np.percentile(_cum_geo, 25, axis=0)
    _gp50 = np.percentile(_cum_geo, 50, axis=0)
    _gp75 = np.percentile(_cum_geo, 75, axis=0)
    _gp90 = np.percentile(_cum_geo, 90, axis=0)

    _fig.add_trace(go.Scatter(
        x=np.concatenate([_gens, _gens[::-1]]),
        y=np.concatenate([_gp90, _gp10[::-1]]),
        fill="toself", fillcolor="rgba(125, 211, 252, 0.08)",
        line=dict(width=0), name="geo-opt 10th\u201390th pct",
    ))
    _fig.add_trace(go.Scatter(
        x=np.concatenate([_gens, _gens[::-1]]),
        y=np.concatenate([_gp75, _gp25[::-1]]),
        fill="toself", fillcolor="rgba(125, 211, 252, 0.15)",
        line=dict(width=0), name="geo-opt 25th\u201375th pct",
    ))
    _fig.add_trace(go.Scatter(
        x=_gens, y=_gp50, mode="lines",
        name=f"geo-opt median (x*={x_opt:.2f})",
        line=dict(color=BLUE, width=3),
    ))

    # --- Pure strategy fan ---
    _pp10 = np.percentile(_cum_pure, 10, axis=0)
    _pp50 = np.percentile(_cum_pure, 50, axis=0)
    _pp90 = np.percentile(_cum_pure, 90, axis=0)

    _fig.add_trace(go.Scatter(
        x=np.concatenate([_gens, _gens[::-1]]),
        y=np.concatenate([_pp90, _pp10[::-1]]),
        fill="toself", fillcolor="rgba(252, 211, 77, 0.06)",
        line=dict(width=0), name="best-pure 10th\u201390th pct",
    ))
    _fig.add_trace(go.Scatter(
        x=_gens, y=_pp50, mode="lines",
        name=f"best-pure median ({_pure_label})",
        line=dict(color=AMBER, width=2, dash="dash"),
    ))

    # Theoretical growth-rate reference lines
    _g_geo_th = p * np.log(max(x_opt * W11 + (1 - x_opt) * W12, 1e-30)) + (1 - p) * np.log(max(x_opt * W21 + (1 - x_opt) * W22, 1e-30))
    _g_pure_th = max(_g1_est, _g2_est)

    _fig.add_trace(go.Scatter(
        x=[0, _N - 1], y=[0, _g_geo_th * (_N - 1)],
        mode="lines", name=f"theoretical g*={_g_geo_th:.4f}/gen",
        line=dict(color=SLATE, width=1, dash="dot"),
    ))
    _fig.add_trace(go.Scatter(
        x=[0, _N - 1], y=[0, _g_pure_th * (_N - 1)],
        mode="lines", name=f"theoretical g_pure={_g_pure_th:.4f}/gen",
        line=dict(color=SLATE, width=1, dash="dot"),
    ))

    _fig.update_layout(
        title=f"Fan Chart: {_n_runs} runs \u00d7 {_N} generations, p={p:.2f}",
        xaxis_title="Generation",
        yaxis_title="Cumulative log fitness",
        height=480,
        legend=dict(x=0.02, y=0.98),
    )

    mo.ui.plotly(_fig)
    return


@app.cell(hide_code=True)
def footer(mo):
    mo.md(r"""
---

## Summary of Key Results

1. **Arithmetic mean misleads**: $\mathbb{E}[W]$ is linear in $x$ and always
   favors pure strategies. But variance kills — a single catastrophic generation
   can wipe out a population.

2. **Geometric mean is correct**: Long-run growth $g(x) = \mathbb{E}[\log W]$
   is concave and can favor **mixed strategies** (bet-hedging).
   *(Requires i.i.d. environments; autocorrelated environments change the analysis.)*

3. **Phase transition**: There exist critical thresholds $p^-$ and $p^+$ such
   that bet-hedging is optimal iff $p^- < p < p^+$. The transition is continuous.
   *(Specific to the 2-phenotype, 2-environment model. Higher-dimensional fitness
   landscapes can have richer phase structure.)*

4. **Kelly criterion**: In the diagonal case ($w_{12}=w_{21}=0$), the optimal
   strategy is $x^* = p$ — bet in proportion to environmental frequencies.
   *(The diagonal case means mismatch is fatal. With partial mismatch fitness,
   $x^* \neq p$ in general.)*

5. **Information has fitness value**: An environmental cue worth $I(E;C)$ bits
   of mutual information increases long-run fitness by **at most** $I(E;C)$ nats.
   Equality holds when proportional betting is feasible.
   *(The exact equality $\Delta g = I(E;C)$ again requires the fatal-mismatch
   model. In the general case, $\Delta g \leq I(E;C)$ is still an upper bound.)*

6. **Entropy tax**: Environmental uncertainty costs exactly $H(E)$ in
   long-run fitness (diagonal case). Information reduces this tax.
   *(Only exact for the diagonal/Kelly model. With non-zero off-diagonal fitness,
   organisms partially buffer against the wrong environment, reducing the cost
   below $H(E)$.)*

### What this model doesn't capture

- **Autocorrelated environments** — real environments have temporal structure;
  organisms can exploit predictability beyond i.i.d. frequency matching.
- **Frequency-dependent selection** — fitness here depends only on the
  environment, not on what other organisms are doing.
- **Continuous phenotype spaces** — two discrete phenotypes is the simplest case;
  real organisms have high-dimensional phenotype distributions.
- **Developmental constraints** — the model assumes the organism can tune $x$
  freely. In reality, stochastic switching mechanisms have mechanistic constraints.
- **Finite population effects** — the geometric mean result is a large-population
  limit. Genetic drift in small populations adds another layer of stochasticity.

---
*Built with [marimo](https://marimo.io). Model from Bergstrom & Lachmann (2004),
Donaldson-Matasci, Lachmann & Bergstrom (2008, 2010).
Written with Claude. Source: [github.com/CharlesR-W/fitness-value-of-information](https://github.com/CharlesR-W/fitness-value-of-information)*
""")
    return


if __name__ == "__main__":
    app.run()
