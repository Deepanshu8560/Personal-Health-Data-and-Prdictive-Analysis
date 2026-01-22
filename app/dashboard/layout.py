from dash import html, dcc
import dash_bootstrap_components as dbc

# Sidebar layout
sidebar = html.Div(
    [
        html.H2("HealthDash", className="display-5 sidebar-title mb-4"),
        dbc.Nav(
            [
                dbc.NavLink([html.I(className="bi bi-speedometer2 me-2"), "Overview"], href="/dashboard/", active="exact"),
                dbc.NavLink([html.I(className="bi bi-moon-stars me-2"), "Sleep Analysis"], href="/dashboard/sleep", active="exact"),
                dbc.NavLink([html.I(className="bi bi-activity me-2"), "Activity Trends"], href="/dashboard/activity", active="exact"),
                dbc.NavLink([html.I(className="bi bi-people me-2"), "Community Insights"], href="/dashboard/community", active="exact"),
            ],
            vertical=True,
            pills=True,
        ),
    ],
    className="sidebar",
    style={
        "position": "fixed",
        "top": 0,
        "left": 0,
        "bottom": 0,
        "width": "18rem",
        "padding": "2rem 1.5rem",
        "color": "#0f172a",
    },
)

# Content area
content = html.Div(
    id="page-content", 
    style={
        "margin-left": "18rem", 
        "padding": "2rem", 
        "min-height": "100vh",
        "background-color": "#f1f5f9" # Light mode background
    }
)

layout = html.Div([dcc.Location(id="url"), sidebar, content])
