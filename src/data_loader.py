import pandas as pd


def load_nsmc(path):
    """Load the NSMC dataset."""
    df = pd.read_csv(path, sep="\t")
    return df


if __name__ == "__main__":
    train = load_nsmc("data/nsmc/ratings_train.txt")

    # 1. Dataset Shape
    # check the data shape
    print("Dataset Shape:", train.shape)

    # 2. Missing Values
    # 결측치(missing values 확인)
    print("\nMissing Values:")
    print(train.isnull().sum())

    # 3. Duplicate Rows
    # 중복값 확인 (duplicated rows)
    print("\nDuplicate Rows:", train.duplicated().sum())

    # 4. Label Distribution
    # 각 값의 등장 확률 검사
    print("\nLabel Distribution:")
    print(train["label"].value_counts())


# 리뷰 길이 계산
train["length"] = train["document"].str.len()

# 전체 리뷰 길이 통계
print("\nReview Length Statistics:")
print(train["length"].describe())

# 레이블별 리뷰 길이 평균
print("\nAverage Length by Label:")
print(train.groupby("label")["length"].mean())