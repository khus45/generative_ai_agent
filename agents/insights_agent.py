from llm import llm

def insight_agent(df):

    prompt = f"""

    Analyze this dataset.

    Give 3 business insights.

    {df.describe()}

    """

    response = llm.invoke(prompt)

    return response.content