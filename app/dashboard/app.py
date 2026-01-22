from dash import Dash
import dash_bootstrap_components as dbc

def create_dash_app(requests_pathname_prefix: str = "/dashboard/") -> Dash:
    app = Dash(
        __name__,
        requests_pathname_prefix=requests_pathname_prefix,
        external_stylesheets=[dbc.themes.BOOTSTRAP, "https://cdn.jsdelivr.net/npm/bootstrap-icons@1.10.5/font/bootstrap-icons.css"],
        suppress_callback_exceptions=True
    )
    
    from app.dashboard.layout import layout
    app.layout = layout
    
    return app
