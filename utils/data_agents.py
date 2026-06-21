def data_agent(df):

    result = f"""
    
    Rows: {df.shape[0]}
    
    Columns: {df.shape[1]}
    
    Missing Values:
    
    {df.isnull().sum()}
    
    """

    return result