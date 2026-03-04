# ============================================================
#  pages/structure/layout.py — Structure & Opérationnel
#  Couvre : A2, A3, B4, C1, C2, C3
# ============================================================

from dash import html, dcc
from config import T, MONO, SERIF
from components.tooltip_info import card_with_tooltip
from data import get_dataframe, get_annees
from data.tooltips import TOOLTIPS

ACCENT = T["accent"]


def _graph(gid, height="240px"):
    return dcc.Loading(
        dcc.Graph(id=gid, style={"height": height}, config={"displayModeBar": False}),
        type="dot", color=ACCENT, style={"minHeight": height},
    )


def _section_title(text):
    return html.Div(text, style={"color": ACCENT, "fontSize": "9px",
        "letterSpacing": "2.5px", "fontFamily": MONO, "fontWeight": "600",
        "marginBottom": "14px", "textTransform": "uppercase"})


def get_layout():
    annees  = get_annees()
    df      = get_dataframe()
    groupes = sorted(df["Goupe_Bancaire"].dropna().unique().tolist())

    return html.Div([

        # ── Header ────────────────────────────────────────────
        html.Div([
            html.Div([
                html.Span("BCEAO · Analyse opérationnelle", style={"color": ACCENT,
                    "fontSize": "10px", "letterSpacing": "2px",
                    "fontFamily": MONO, "fontWeight": "600"}),
                html.H1("Structure & Efficacité Opérationnelle", style={"margin": "6px 0 0",
                    "fontSize": "20px", "fontWeight": "300", "color": T["text"],
                    "fontFamily": SERIF, "letterSpacing": "0.3px"}),
                html.P("Réseau · Personnel · Comptes · Productivité · Corrélations",
                    style={"color": T["muted"], "fontSize": "11px",
                           "fontFamily": MONO, "marginTop": "4px"}),
            ]),
            html.Div([
                html.Div([
                    html.Div("ANNÉE", style={"color": T["muted"], "fontSize": "9px",
                        "letterSpacing": "1.5px", "fontFamily": MONO, "marginBottom": "8px"}),
                    dcc.Dropdown(id="str-dropdown-annee",
                        options=[{"label": str(y), "value": y} for y in annees],
                        value=max(annees), clearable=False,
                        style={"width": "110px", "fontSize": "12px"}),
                ]),
                html.Div([
                    html.Div("GROUPE", style={"color": T["muted"], "fontSize": "9px",
                        "letterSpacing": "1.5px", "fontFamily": MONO, "marginBottom": "8px"}),
                    dcc.Dropdown(id="str-dropdown-groupe",
                        options=[{"label": "Tous", "value": "tous"}] +
                                [{"label": g.replace("Groupes ", ""), "value": g}
                                 for g in groupes],
                        value="tous", clearable=False,
                        style={"width": "200px", "fontSize": "12px"}),
                ], style={"marginLeft": "12px"}),
            ], style={"display": "flex", "alignItems": "flex-end"}),
        ], style={"display": "flex", "alignItems": "center",
            "justifyContent": "space-between", "padding": "20px 28px",
            "borderBottom": f"1px solid {T['border']}",
            "background": f"linear-gradient(135deg, {T['card']} 0%, {T['bg']} 100%)"}),

        # ── KPI Row ───────────────────────────────────────────
        dcc.Loading(
            html.Div(id="str-kpis", style={"display": "grid",
                "gridTemplateColumns": "repeat(5, 1fr)", "gap": "1px",
                "background": T["border"], "borderBottom": f"1px solid {T['border']}"}),
            type="dot", color=ACCENT,
        ),

        # ── Corps ─────────────────────────────────────────────
        html.Div([

            # Ligne 1 : Evolution agences+effectif | Comptes par groupe
            html.Div([
                card_with_tooltip(
                    tooltip_data=TOOLTIPS["str-reseau-evol"],
                    children=[
                        _section_title("Évolution réseau & personnel par année"),   # A2
                        _graph("str-graph-reseau-evol", "230px"),
                    ],
                    extra_style={"flex": "1.4", "marginRight": "14px"},
                ),
                card_with_tooltip(
                    tooltip_data=TOOLTIPS["str-comptes-groupe"],
                    children=[
                        _section_title("Volume de comptes par groupe bancaire"),    # A3
                        _graph("str-graph-comptes-groupe", "230px"),
                    ],
                    extra_style={"flex": "1"},
                ),
            ], style={"display": "flex", "marginBottom": "14px"}),

            # Ligne 2 : Capitalisation Continentaux vs Régionaux | Evolution EMPLOI
            html.Div([
                card_with_tooltip(
                    tooltip_data=TOOLTIPS["str-capitalisation"],
                    children=[
                        _section_title("Capitalisation : Continentaux vs Régionaux"),  # B4
                        _graph("str-graph-capitalisation", "230px"),
                    ],
                    extra_style={"flex": "1", "marginRight": "14px"},
                ),
                card_with_tooltip(
                    tooltip_data=TOOLTIPS["str-emploi"],
                    children=[
                        _section_title("Évolution de l'EMPLOI sectoriel"),             # C1
                        _graph("str-graph-emploi", "230px"),
                    ],
                    extra_style={"flex": "1"},
                ),
            ], style={"display": "flex", "marginBottom": "14px"}),

            # Ligne 3 : Productivité personnel | Scatter Agences vs Bilan
            html.Div([
                card_with_tooltip(
                    tooltip_data=TOOLTIPS["str-productivite"],
                    children=[
                        html.Div([
                            _section_title("Productivité du personnel"),               # C2
                            dcc.Dropdown(id="str-dropdown-productivite",
                                options=[
                                    {"label": "COMPTE / EFFECTIF", "value": "compte_eff"},
                                    {"label": "BILAN / EFFECTIF",  "value": "bilan_eff"},
                                ],
                                value="compte_eff", clearable=False,
                                style={"width": "200px", "fontSize": "11px"}),
                        ], style={"display": "flex", "alignItems": "center",
                                  "justifyContent": "space-between", "marginBottom": "14px"}),
                        _graph("str-graph-productivite", "230px"),
                    ],
                    extra_style={"flex": "1", "marginRight": "14px"},
                ),
                card_with_tooltip(
                    tooltip_data=TOOLTIPS["str-scatter-agences"],
                    children=[
                        _section_title("Corrélation Agences vs Bilan (régression)"),   # C3 / E4
                        _graph("str-graph-scatter-agences", "230px"),
                    ],
                    extra_style={"flex": "1"},
                ),
            ], style={"display": "flex"}),

        ], style={"padding": "16px 24px", "flex": "1", "overflow": "auto"}),

    ], style={"display": "flex", "flexDirection": "column", "minHeight": "100vh",
        "background": T["bg"], "color": T["text"]})
