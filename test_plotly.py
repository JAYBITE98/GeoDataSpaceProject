import plotly.express as px

# Very simple test: a bar chart
df = px.data.iris()
fig = px.scatter(df, x='sepal_width', y='sepal_length', color='species')
fig.show()