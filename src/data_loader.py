import pandas as pd
def load_nsmc(path):
    """Load the NSMC dataset."""
    df = pd.read_csv(path, sep="\t")
    return df
