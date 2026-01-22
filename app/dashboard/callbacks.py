from dash import Input, Output, html, dcc
import dash_bootstrap_components as dbc
import plotly.express as px
import pandas as pd
import numpy as np
from app.dashboard.components import StatCard

def register_callbacks(app):
    @app.callback(Output("page-content", "children"), [Input("url", "pathname")])
    def render_page_content(pathname):
        # Common graph layout settings
        graph_template = "plotly_white"
        
        if pathname == "/dashboard/" or pathname == "/dashboard":
            # Mock Data
            dates = pd.date_range(start="2024-01-01", periods=30)
            steps = np.random.randint(5000, 15000, size=30)
            df_steps = pd.DataFrame({"Date": dates, "Steps": steps})
            
            fig_steps = px.line(df_steps, x="Date", y="Steps", title="Steps Trend (Last 30 Days)", markers=True)
            fig_steps.update_layout(template=graph_template, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            
            return html.Div([
                html.H3("Overview", className="mb-4"),
                dbc.Row([
                    dbc.Col(StatCard("Avg Steps", "8,432", "+5%", "up"), width=3),
                    dbc.Col(StatCard("Calories", "2,100", "-2%", "down"), width=3),
                    dbc.Col(StatCard("Avg Sleep", "7h 12m", "Stable", "neutral"), width=3),
                    dbc.Col(StatCard("Health Score", "88", "+1.2", "up"), width=3),
                ], className="mb-4"),
                
                html.Div([
                    dcc.Graph(figure=fig_steps)
                ], className="graph-container")
            ])
            
        elif pathname == "/dashboard/sleep":
            days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
            weeks = ["Week 1", "Week 2", "Week 3", "Week 4"]
            sleep_quality = np.random.randint(50, 100, size=(4, 7))
            
            fig_sleep = px.imshow(sleep_quality, labels=dict(x="Day", y="Week", color="Quality Score"), x=days, y=weeks, title="Sleep Quality Heatmap")
            fig_sleep.update_layout(template=graph_template, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            
            return html.Div([
                html.H3("Sleep Analysis", className="mb-4"),
                dbc.Row([
                    dbc.Col(StatCard("Avg Deep Sleep", "1h 45m", "+10m", "up"), width=4),
                    dbc.Col(StatCard("Resting HR", "58 bpm", "-2 bpm", "up"), width=4),
                    dbc.Col(StatCard("Sleep Debt", "45m", "High", "down"), width=4),
                ], className="mb-4"),
                html.Div([dcc.Graph(figure=fig_sleep)], className="graph-container")
            ])
            
        elif pathname == "/dashboard/activity":
            activities = ["Walking", "Running", "Cycling", "Swimming"]
            calories = [300, 500, 400, 600]
            fig_activity = px.bar(x=activities, y=calories, title="Calories Burned by Activity", labels={"x": "Activity", "y": "Calories"})
            fig_activity.update_layout(template=graph_template, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')

            return html.Div([
                html.H3("Activity Trends", className="mb-4"),
                dbc.Row([
                    dbc.Col(StatCard("Active Minutes", "45m", "+5m", "up"), width=6),
                    dbc.Col(StatCard("Workouts", "12", "+2", "up"), width=6),
                ], className="mb-4"),
                html.Div([dcc.Graph(figure=fig_activity)], className="graph-container")
            ])
            
        elif pathname == "/dashboard/community":
            from app.services.privacy import privacy_service
            trends = privacy_service.get_community_trends()
            
            return html.Div([
                html.H3("Community Insights", className="mb-4"),
                html.P("Compare yourself with the community average (Anonymized).", className="lead mb-4"),
                dbc.Row([
                    dbc.Col(StatCard("Community Avg Steps", f"{trends['avg_steps']}", "Target: 10k", "neutral"), width=4),
                    dbc.Col(StatCard("Community Avg Sleep", f"{trends['avg_sleep']:.1f} hrs", "Goal: 8h", "neutral"), width=4),
                    dbc.Col(StatCard("Community Activity", f"{trends['avg_activity_score']:.1f}", "/ 10", "neutral"), width=4),
                ])
            ])
            
        return html.Div(
            [
                html.H1("404: Not found", className="text-danger"),
                html.Hr(),
                html.P(f"The pathname {pathname} was not recognised..."),
            ],
            className="p-3 bg-light rounded-3",
        )
