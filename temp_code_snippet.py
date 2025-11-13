try:
    x = bank_statements_retriever()
    for name, df in x.items():
        print(df.columns)
except Exception as e:
    print("Error in the data importing section pls contact the technical team")
    raise


