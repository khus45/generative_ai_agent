def clean_data(df):

    df = df.drop_duplicates()

    numeric_cols = df.select_dtypes(
        include="number"
    ).columns

    for col in numeric_cols:

        df[col] = df[col].fillna(
            df[col].median()
        )

    return df