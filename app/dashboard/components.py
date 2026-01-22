from dash import html

def StatCard(title, value, trend=None, trend_type="neutral"):
    """
    Reusable Stat Card Component.
    trend_type: 'up', 'down', 'neutral'
    """
    trend_icon = ""
    trend_color = "trend-neutral"
    
    if trend_type == "up":
        trend_icon = "bi bi-arrow-up-short"
        trend_color = "trend-up"
    elif trend_type == "down":
        trend_icon = "bi bi-arrow-down-short"
        trend_color = "trend-down"
        
    return html.Div([
        html.H6(title, className="card-title"),
        html.Div([
            html.Span(value, className="card-value"),
            html.Span([
                html.I(className=trend_icon) if trend else "",
                f" {trend}" if trend else ""
            ], className=f"card-trend {trend_color} ms-2")
        ], className="d-flex align-items-baseline"),
    ], className="stat-card h-100")
