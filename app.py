import pandas as pd
import numpy as np
from dash import Dash, dcc, html, Input, Output    #Dash is built on top of Flask.
import plotly.express as px
import plotly.graph_objects as go


# Load data
df = pd.read_csv("data/processed_inventory_data.csv")
product_stats = pd.read_csv("data/product_inventory_metrics.csv") #summarized product-level metrics

df["date"] = pd.to_datetime(df["date"])
#when data is saved to CSV and loaded again, Converts the date column back to real datetime type.

# Service level z-scores
service_levels = {
    "90%": 1.28,
    "95%": 1.65,
    "99%": 2.33
}


# Create app
app = Dash(__name__)   # name: to tell Dash: This application is located in the current Python module.
# here Dash internally creates a Flask application as from flask import Flask
server = app.server

# app = Dash application
# server = underlying Flask application


#This defines what appears on the page.
#Dash layout is like the HTML structure of dashboard.
app.layout = html.Div([      

    html.H1("Supply Chain Inventory Decision Dashboard"),

    html.P(
        "This dashboard helps inventory planners evaluate demand patterns, "
        "calculate safety stock, estimate reorder points, and make reorder decisions."
    ),

    html.Div([

        html.Div([
            html.Label("Select Store"),
            dcc.Dropdown(
                options=sorted(product_stats["store_id"].unique()),
                value=product_stats["store_id"].unique()[0],
                id="store-dropdown"
            )
        ], style={"width": "24%", "display": "inline-block", "padding": "10px"}),

        html.Div([
            html.Label("Select Category"),
            dcc.Dropdown(
                options=sorted(product_stats["category"].unique()),
                value=product_stats["category"].unique()[0],
                id="category-dropdown"
            )
        ], style={"width": "24%", "display": "inline-block", "padding": "10px"}),

        html.Div([
            html.Label("Select Product SKU"),
            dcc.Dropdown(
                id="sku-dropdown"
                #This dropdown starts empty. It will be filled dynamically by the first callback.
            )
        ], style={"width": "24%", "display": "inline-block", "padding": "10px"}),

        html.Div([
            html.Label("Service Level"),
            dcc.RadioItems(
                options=list(service_levels.keys()),
                value="95%",
                id="service-level-radio",
                inline=True
            )
        ], style={"width": "24%", "display": "inline-block", "padding": "10px"}),

    ]),

    html.Div([
        html.Label("Lead Time Override"),
        dcc.Slider(
            min=1,
            max=30,
            step=1,
            value=7,
            marks={i: str(i) for i in [1, 3, 7, 14, 21, 30]},
            id="lead-time-slider"
        )
    ], style={"padding": "20px"}),

    html.Div(id="kpi-cards"),

    # This is an empty placeholder.The callback will fill it with KPI cards.

    dcc.Graph(id="demand-trend"),
    dcc.Graph(id="inventory-bar"),
    dcc.Graph(id="service-level-chart"),
    dcc.Graph(id="animated-category-demand")

    # These are empty graph placeholders. The callback will fill them with charts.
])


## Callback to update product dropdown

@app.callback(
        #When the user changes: store-dropdown and category-dropdown Dash updates: sku-dropdown options, sku-dropdown value
    Output("sku-dropdown", "options"),
    Output("sku-dropdown", "value"),
    Input("store-dropdown", "value"),
    Input("category-dropdown", "value")
)
def update_sku_dropdown(selected_store, selected_category):

    filtered = product_stats[
        (product_stats["store_id"] == selected_store) &
        (product_stats["category"] == selected_category)
    ]

    sku_options = sorted(filtered["sku"].unique())

    if len(sku_options) == 0:
        return [], None

    return sku_options, sku_options[0]

# Returns two things: SKU dropdown option default selected SKU


### Main callback
#This callback updates four page elements(outputs)
#So whenever the user changes store, category, SKU, service level, or lead time, the dashboard updates
@app.callback(
    Output("kpi-cards", "children"),
    Output("demand-trend", "figure"),
    Output("inventory-bar", "figure"),
    Output("service-level-chart", "figure"),
    Output("animated-category-demand", "figure"),
    Input("store-dropdown", "value"),
    Input("category-dropdown", "value"),
    Input("sku-dropdown", "value"),
    Input("service-level-radio", "value"),
    Input("lead-time-slider", "value")

)
def update_dashboard(selected_store, selected_category, selected_sku, selected_service_level, lead_time):
#These arguments match the callback inputs
    z_score = service_levels[selected_service_level]

#This finds the row for the selected store, category, and SKU.
    # selected_metrics = product_stats[
    #     (product_stats["store_id"] == selected_store) &
    #     (product_stats["category"] == selected_category) &
    #     (product_stats["sku"] == selected_sku)
    # ].iloc[0]  #Take the first matching row

    if selected_sku is None:
        return html.Div("No SKU available for this store/category."), {}, {}, {}, {}

    filtered_metrics = product_stats[
        (product_stats["store_id"] == selected_store) &
        (product_stats["category"] == selected_category) &
        (product_stats["sku"] == selected_sku)
    ]

    if filtered_metrics.empty:
        return html.Div("No data available for this selection."), {}, {}, {}, {}

    selected_metrics = filtered_metrics.iloc[0]


    avg_daily_demand = selected_metrics["avg_daily_demand"]
    demand_std = selected_metrics["demand_std"]
    avg_inventory = selected_metrics["avg_inventory"]

    safety_stock = z_score * demand_std * np.sqrt(lead_time)

    reorder_point = (avg_daily_demand * lead_time) + safety_stock

    status = "Reorder Now" if avg_inventory <= reorder_point else "Healthy Stock"

    status_color = "#f8d7da" if status == "Reorder Now" else "#d4edda"

    kpi_cards = html.Div([ #This creates the summary cards at the top of the dashboard.

        html.Div([
            html.H3(f"{avg_daily_demand:.1f}"),
            html.P("Average Daily Demand")
        ], style={"width": "16%", "display": "inline-block", "padding": "15px"}),

        html.Div([
            html.H3(f"{demand_std:.1f}"),
            html.P("Demand Variability")
        ], style={"width": "16%", "display": "inline-block", "padding": "15px"}),

        html.Div([
            html.H3(f"{safety_stock:.0f}"),
            html.P("Recommended Safety Stock")
        ], style={"width": "16%", "display": "inline-block", "padding": "15px"}),

        html.Div([
            html.H3(f"{reorder_point:.0f}"),
            html.P("Reorder Point")
        ], style={"width": "16%", "display": "inline-block", "padding": "15px"}),

        html.Div([
            html.H3(f"{avg_inventory:.0f}"),
            html.P("Average Inventory")
        ], style={"width": "16%", "display": "inline-block", "padding": "15px"}),

        html.Div([
            html.H3(status),
            html.P("Inventory Decision")
        ], style={
            "width": "16%",
            "display": "inline-block",
            "padding": "15px",
            "backgroundColor": status_color
        }),

    ])
    
  #Filter detailed data
    filtered_df = df[
    (df["store_id"] == selected_store) &
    (df["category"] == selected_category) &
    (df["sku"] == selected_sku)
].copy()   #Using .copy() avoids pandas warnings/errors.

    # demand_fig = px.line(
    #     filtered_df,
    #     x="date",
    #     y="units_sold",
    #     title=f"Daily Demand Trend for {selected_sku}",
    #     labels={"units_sold": "Units Sold", "date": "Date"}
    # )



    filtered_df["demand_7d_avg"] = (
        filtered_df["units_sold"]
        .rolling(window=7)
        .mean()
    )

    demand_fig = px.line(
        filtered_df,
        x="date",
        y=["units_sold", "demand_7d_avg"],
        title=f"Demand Trend for {selected_sku}",
        labels={
            "value": "Units Sold",
            "date": "Date",
            "variable": "Series"
        }
    )


    inventory_fig = go.Figure()

    inventory_fig.add_bar(
        x=["Average Inventory", "Safety Stock", "Reorder Point"],
        y=[avg_inventory, safety_stock, reorder_point]
    )

    inventory_fig.update_layout(
        title="Inventory Position vs Recommended Reorder Point",
        yaxis_title="Units"
    )

    service_df = pd.DataFrame({
        "Service Level": ["90%", "95%", "99%"],
        "Safety Stock": [
            service_levels["90%"] * demand_std * np.sqrt(lead_time),
            service_levels["95%"] * demand_std * np.sqrt(lead_time),
            service_levels["99%"] * demand_std * np.sqrt(lead_time)
        ]
    })

    service_fig = px.bar(
        service_df,
        x="Service Level",
        y="Safety Stock",
        title="Safety Stock Sensitivity by Service Level",
        labels={"Safety Stock": "Recommended Safety Stock"}
    )


    


    animated_df = df[
    (df["store_id"] == selected_store)
].copy()

    animated_df["month"] = animated_df["date"].dt.strftime("%Y-%m")

    animated_df = (
    animated_df
    .groupby(["month", "category"], as_index=False)["units_sold"]
    .sum()
)

    animated_fig = px.bar(
    animated_df,
    x="category",
    y="units_sold",
    color="category",
    animation_frame="month",
    title=f"Monthly Demand by Category for Store {selected_store}",
    labels={
        "category": "Product Category",
        "units_sold": "Total Units Sold",
        "month": "Month"
    }
)

    animated_fig.update_layout(
    title={
        "text": f"Monthly Demand by Category for Store {selected_store}",
        "x": 0.5,
        "xanchor": "center"
    },
    xaxis_title="Product Category",
    yaxis_title="Total Units Sold",
    legend_title_text="Category",
    template="plotly_white",
    margin=dict(l=60, r=40, t=80, b=60),
    height=500
)

    animated_fig.update_xaxes(tickangle=30)
    animated_fig.update_yaxes(tickformat=",")

    return kpi_cards, demand_fig, inventory_fig, service_fig, animated_fig

if __name__ == "__main__":
    app.run(debug=True)



# Browser
#    ↓
# Dash App
#    ↓
# Flask Development Server
#    ↓
# my Laptop