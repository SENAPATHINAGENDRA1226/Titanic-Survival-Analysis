# Titanic Survival Analysis
# Author: Nagendra
# Description: Exploratory Data Analysis of Titanic dataset

import pandas as pd
import matplotlib.pyplot as plt


def load_data():
    """Load Titanic dataset"""
    url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
    df = pd.read_csv(url)
    return df


def clean_data(df):
    """Handle missing values and clean dataset"""
    df["Age"] = df["Age"].fillna(df["Age"].median())
    df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])
    df = df.drop(columns=["Cabin"])
    return df


def feature_engineering(df):
    """Create new features"""
    df["FamilySize"] = df["SibSp"] + df["Parch"] + 1

    df["AgeGroup"] = pd.cut(
        df["Age"],
        bins=[0, 18, 40, 60, 100],
        labels=["Child", "Adult", "MiddleAge", "Senior"]
    )
    return df


def basic_analysis(df):
    """Print key statistics"""
    print("\n===== BASIC ANALYSIS =====")
    print(f"Total Passengers: {df.shape[0]}")
    print(f"Overall Survival Rate: {df['Survived'].mean() * 100:.2f}%")

    print("\nSurvival Rate by Gender:")
    print(df.groupby("Sex")["Survived"].mean())

    print("\nSurvival Rate by Passenger Class:")
    print(df.groupby("Pclass")["Survived"].mean())

    print("\nSurvival Rate by Age Group:")
    print(df.groupby("AgeGroup")["Survived"].mean())


def visualize(df):
    """Generate visualizations"""

    # Survival by Gender
    df.groupby("Sex")["Survived"].mean().plot(kind="bar", color=["blue", "pink"])
    plt.title("Survival Rate by Gender")
    plt.ylabel("Survival Rate")
    plt.show()

    # Survival by Class
    df.groupby("Pclass")["Survived"].mean().plot(kind="bar")
    plt.title("Survival Rate by Passenger Class")
    plt.ylabel("Survival Rate")
    plt.show()


def main():
    df = load_data()
    df = clean_data(df)
    df = feature_engineering(df)
    basic_analysis(df)
    visualize(df)


if __name__ == "__main__":
    main()