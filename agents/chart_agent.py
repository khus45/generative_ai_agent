import plotly.express as px

def chart_agent(df):

    numeric_col = df.select_dtypes(
        include="number"
    ).columns[0]

    fig = px.histogram(
        df,
        x=numeric_col
    )

    return fig