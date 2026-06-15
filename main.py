import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from dash import Dash, dcc, html, Input, Output

# ------------------------------------------------------------
# 1. Load data
# ------------------------------------------------------------
df = px.data.gapminder()
df_2007 = df[df['year'] == 2007].copy()

# ------------------------------------------------------------
# 2. Add latitude / longitude for each country
# ------------------------------------------------------------
country_coords = {
    'Afghanistan': (33.0, 65.0), 'Albania': (41.0, 20.0), 'Algeria': (28.0, 3.0),
    'Angola': (-12.5, 18.5), 'Argentina': (-38.4, -63.6), 'Australia': (-25.0, 135.0),
    'Austria': (47.5, 13.5), 'Bahrain': (26.0, 50.5), 'Bangladesh': (24.0, 90.0),
    'Belgium': (50.5, 4.5), 'Benin': (9.5, 2.3), 'Bolivia': (-17.0, -65.0),
    'Bosnia and Herzegovina': (44.0, 18.0), 'Botswana': (-22.0, 24.0),
    'Brazil': (-10.0, -55.0), 'Bulgaria': (42.7, 25.5), 'Burkina Faso': (12.0, -2.0),
    'Burundi': (-3.5, 29.9), 'Cambodia': (12.5, 105.0), 'Cameroon': (6.0, 12.5),
    'Canada': (56.0, -106.0), 'Central African Republic': (7.0, 21.0),
    'Chad': (15.0, 19.0), 'Chile': (-30.0, -71.0), 'China': (35.0, 105.0),
    'Colombia': (4.0, -72.0), 'Comoros': (-11.6, 43.3), 'Congo Dem. Rep.': (-4.0, 21.0),
    'Congo Rep.': (-1.0, 15.0), 'Costa Rica': (9.9, -84.1), "Cote d'Ivoire": (7.5, -5.5),
    'Croatia': (45.1, 15.2), 'Cuba': (21.5, -80.0), 'Cyprus': (35.0, 33.0),
    'Czech Republic': (49.8, 15.5), 'Denmark': (56.0, 10.0), 'Djibouti': (11.5, 42.5),
    'Dominican Republic': (18.8, -70.2), 'Ecuador': (-1.5, -78.5), 'Egypt': (27.0, 30.0),
    'El Salvador': (13.8, -88.9), 'Equatorial Guinea': (1.5, 10.5), 'Eritrea': (15.0, 39.0),
    'Ethiopia': (8.0, 38.0), 'Finland': (64.0, 26.0), 'France': (46.0, 2.0),
    'Gabon': (-1.0, 11.8), 'Gambia': (13.5, -15.5), 'Germany': (51.0, 9.0),
    'Ghana': (7.5, -1.0), 'Greece': (38.0, 23.0), 'Guatemala': (15.7, -90.4),
    'Guinea': (11.0, -10.0), 'Guinea-Bissau': (12.0, -15.0), 'Haiti': (18.9, -72.8),
    'Honduras': (15.0, -86.5), 'Hong Kong, China': (22.3, 114.2), 'Hungary': (47.0, 20.0),
    'Iceland': (65.0, -18.0), 'India': (20.0, 77.0), 'Indonesia': (-5.0, 120.0),
    'Iran': (32.0, 53.0), 'Iraq': (33.0, 44.0), 'Ireland': (53.0, -8.0),
    'Israel': (31.0, 34.8), 'Italy': (42.8, 12.8), 'Jamaica': (18.1, -77.4),
    'Japan': (36.0, 138.0), 'Jordan': (31.0, 36.0), 'Kenya': (1.0, 38.0),
    'Kuwait': (29.3, 47.9), 'Lebanon': (33.8, 35.8), 'Lesotho': (-29.5, 28.5),
    'Liberia': (6.5, -9.5), 'Libya': (27.0, 17.0), 'Madagascar': (-18.8, 46.9),
    'Malawi': (-13.5, 34.0), 'Malaysia': (2.5, 112.5), 'Mali': (17.0, -4.0),
    'Mauritania': (20.0, -12.0), 'Mauritius': (-20.3, 57.5), 'Mexico': (23.0, -102.0),
    'Mongolia': (46.0, 105.0), 'Montenegro': (42.7, 19.3), 'Morocco': (32.0, -5.0),
    'Mozambique': (-18.3, 35.0), 'Myanmar': (22.0, 96.0), 'Namibia': (-22.0, 17.0),
    'Nepal': (28.0, 84.0), 'Netherlands': (52.2, 5.6), 'New Zealand': (-41.0, 174.0),
    'Nicaragua': (12.9, -84.9), 'Niger': (17.6, 8.1), 'Nigeria': (9.0, 8.0),
    'Norway': (62.0, 10.0), 'Oman': (21.0, 57.0), 'Pakistan': (30.0, 70.0),
    'Panama': (9.0, -80.0), 'Paraguay': (-23.0, -58.0), 'Peru': (-10.0, -76.0),
    'Philippines': (13.0, 122.0), 'Poland': (52.0, 19.0), 'Portugal': (39.0, -8.0),
    'Puerto Rico': (18.2, -66.5), 'Romania': (45.9, 24.9), 'Rwanda': (-2.0, 30.0),
    'Saudi Arabia': (23.7, 44.9), 'Senegal': (14.5, -14.5), 'Serbia': (44.0, 21.0),
    'Sierra Leone': (8.5, -11.5), 'Singapore': (1.3, 103.8), 'Slovakia': (48.7, 19.7),
    'Slovenia': (46.1, 14.8), 'Somalia': (5.0, 48.0), 'South Africa': (-29.0, 24.0),
    'Korea, Rep.': (35.9, 127.8), 'Spain': (40.0, -4.0), 'Sri Lanka': (7.0, 81.0),
    'Sudan': (12.8, 30.2), 'Swaziland': (-26.5, 31.5), 'Sweden': (62.0, 15.0),
    'Switzerland': (46.8, 8.2), 'Syria': (35.0, 38.0), 'Taiwan': (23.8, 121.0),
    'Tanzania': (-6.0, 35.0), 'Thailand': (15.0, 101.0), 'Togo': (8.0, 1.2),
    'Trinidad and Tobago': (10.7, -61.3), 'Tunisia': (34.0, 9.0), 'Turkey': (39.0, 35.0),
    'Uganda': (1.0, 32.0), 'United Kingdom': (54.0, -2.0), 'United States': (37.0, -96.0),
    'Uruguay': (-32.5, -55.8), 'Venezuela': (7.0, -65.0), 'Vietnam': (16.0, 106.0),
    'West Bank and Gaza': (31.9, 35.2), 'Yemen, Rep.': (15.5, 47.5), 'Zambia': (-14.0, 28.0),
    'Zimbabwe': (-19.0, 29.0)
}

df_2007['lat'] = df_2007['country'].map(lambda c: country_coords.get(c, (0, 0))[0])
df_2007['lon'] = df_2007['country'].map(lambda c: country_coords.get(c, (0, 0))[1])

# ------------------------------------------------------------
# 3. Build map
# ------------------------------------------------------------
fig_map = go.Figure(go.Scattermap(
    lat=df_2007['lat'],
    lon=df_2007['lon'],
    mode='markers',
    marker=dict(
        size=df_2007['pop'] / df_2007['pop'].max() * 50 + 5,
        color=df_2007['lifeExp'],
        colorscale='Viridis',
        colorbar=dict(title='Life Expectancy'),
        sizemode='diameter',
        opacity=0.8
    ),
    text=df_2007['country'],
    hovertemplate='<b>%{text}</b><br>Life Exp: %{marker.color:.1f}<extra></extra>',
    customdata=df_2007[['country', 'gdpPercap', 'lifeExp', 'pop', 'continent']].values.tolist()
))

fig_map.update_layout(
    title='World Life Expectancy 2007 (click any bubble)',
    map=dict(
        style='carto-positron',
        zoom=1.2,
        center=dict(lat=20, lon=10)
    ),
    margin=dict(l=0, r=0, t=40, b=0),
    height=450
)

# ------------------------------------------------------------
# 4. Three additional non-map graphs
# ------------------------------------------------------------
top10 = df_2007.nlargest(10, 'gdpPercap')

# FIX: explicit tick formatting for Top 10 bar chart
fig_bar_top10 = px.bar(
    top10, x='country', y='gdpPercap', color='continent',
    title='Top 10 GDP per Capita (2007)',
    labels={'gdpPercap': 'GDP per Capita (USD)', 'country': 'Country'}
)
fig_bar_top10.update_yaxes(
    tickvals=[0, 10000, 20000, 30000, 40000, 50000],
    ticktext=['0', '10k', '20k', '30k', '40k', '50k']
)

fig_scatter = px.scatter(
    df_2007, x='gdpPercap', y='lifeExp', size='pop',
    color='continent', hover_name='country', log_x=True,
    title='GDP per Capita vs Life Expectancy (2007)',
    labels={'gdpPercap': 'GDP per Capita (USD)', 'lifeExp': 'Life Expectancy'}
)

df_2007['log_pop'] = np.log10(df_2007['pop'])
fig_hist = px.histogram(
    df_2007, x='log_pop', nbins=30,
    title='Distribution of Country Populations (2007)',
    labels={'log_pop': 'Population (log10 scale)'},
    color_discrete_sequence=['steelblue']
)
fig_hist.update_xaxes(
    tickvals=[4, 5, 6, 7, 8, 9],
    ticktext=['10K', '100K', '1M', '10M', '100M', '1B']
)
fig_hist.update_layout(yaxis_title='Number of Countries')

# ------------------------------------------------------------
# 5. Dash app layout
# ------------------------------------------------------------
app = Dash(__name__)

app.layout = html.Div([
    html.H1("Task 1.3: Geo-spatial Data & Interactive Visualizations",
            style={'textAlign': 'center'}),

    html.H3("Interactive Map (click on a country's bubble)"),
    dcc.Graph(id='map', figure=fig_map),

    html.H3("GDP per Capita of Selected Country"),
    dcc.Graph(id='bar_chart'),

    html.Hr(),
    html.H3("Additional Non-Map Graphs"),
    dcc.Graph(figure=fig_bar_top10),
    dcc.Graph(figure=fig_scatter),
    dcc.Graph(figure=fig_hist)
])

# ------------------------------------------------------------
# 6. Callback — 3 subplots each with own y-axis
# ------------------------------------------------------------
@app.callback(
    Output('bar_chart', 'figure'),
    Input('map', 'clickData')
)
def update_bar(clickData):
    if clickData is None:
        return px.bar(title='Click on a country bubble in the map above')

    point = clickData['points'][0]
    cd = point.get('customdata')

    if cd and len(cd) >= 5:
        country_name = cd[0]
        gdp       = float(cd[1])
        lifeexp   = float(cd[2])
        pop       = float(cd[3])
        continent = cd[4]
    else:
        country_name = point.get('text')
        if not country_name:
            return px.bar(title='Could not detect country — try clicking again')
        row = df_2007[df_2007['country'] == country_name]
        if row.empty:
            return px.bar(title=f'Country "{country_name}" not found')
        row = row.iloc[0]
        gdp       = row['gdpPercap']
        lifeexp   = row['lifeExp']
        pop       = row['pop']
        continent = row['continent']

    fig = make_subplots(
        rows=1, cols=3,
        subplot_titles=[
            f'GDP per Capita (USD)<br><b>${gdp:,.0f}</b>',
            f'Life Expectancy (yrs)<br><b>{lifeexp:.1f} yrs</b>',
            f'Population<br><b>{pop/1_000_000:.1f}M</b>'
        ]
    )

    # FIX: explicit name and hovertemplate removes "trace 2" tooltip
    fig.add_trace(
        go.Bar(
            x=['GDP per Capita'], y=[gdp],
            marker_color='steelblue',
            name='GDP per Capita',
            hovertemplate=f'<b>GDP per Capita</b><br>${gdp:,.0f}<extra></extra>',
            showlegend=False
        ),
        row=1, col=1
    )
    fig.add_trace(
        go.Bar(
            x=['Life Expectancy'], y=[lifeexp],
            marker_color='tomato',
            name='Life Expectancy',
            hovertemplate=f'<b>Life Expectancy</b><br>{lifeexp:.1f} yrs<extra></extra>',
            showlegend=False
        ),
        row=1, col=2
    )
    fig.add_trace(
        go.Bar(
            x=['Population'], y=[pop / 1_000_000],
            marker_color='mediumseagreen',
            name='Population',
            hovertemplate=f'<b>Population</b><br>{pop/1_000_000:.1f}M<extra></extra>',
            showlegend=False
        ),
        row=1, col=3
    )

    fig.update_yaxes(title_text='USD ($)', row=1, col=1)
    fig.update_yaxes(title_text='Years', row=1, col=2)
    fig.update_yaxes(title_text='Millions', row=1, col=3)

    fig.update_layout(
        title_text=f'{country_name} — Key Indicators (2007)  |  Continent: {continent}',
        height=400
    )

    return fig

# ------------------------------------------------------------
# 7. Run
# ------------------------------------------------------------
if __name__ == '__main__':
    app.run(debug=True, port=8050)