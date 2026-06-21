def supervisor(query):

    query = query.lower()

    if "missing" in query:

        return "data"

    elif "statistics" in query:

        return "eda"

    elif "chart" in query:

        return "chart"

    elif "plot" in query:

        return "chart"

    elif "insight" in query:

        return "insight"

    return "insight"