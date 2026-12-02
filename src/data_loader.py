import pandas as pd


def load_nsmc(path):
    """Load the NSMC dataset."""
    df = pd.read_csv(path, sep="\t")
    return df


if __name__ == "__main__":
    train = load_nsmc("data/nsmc/ratings_train.txt")

    print(train.head())
    print(train.shape)
    print(train.info())