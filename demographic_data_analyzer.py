import pandas as pd


def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv("adult.data.csv")

    # Optional cleaning to avoid problems if the CSV has spaces in text columns
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].str.strip()

    # How many of each race are represented in this dataset?
    race_count = df["race"].value_counts()

    # What is the average age of men?
    average_age_men = round(df.loc[df["sex"] == "Male", "age"].mean(), 1)

    # What is the percentage of people who have a Bachelor's degree?
    percentage_bachelors = round(
        (df["education"].eq("Bachelors").sum() / len(df)) * 100,
        1
    )

    # What percentage of people with advanced education make more than 50K?
    higher_education_degrees = ["Bachelors", "Masters", "Doctorate"]

    higher_education = df[df["education"].isin(higher_education_degrees)]
    lower_education = df[~df["education"].isin(higher_education_degrees)]

    higher_education_rich = round(
        (higher_education["salary"].eq(">50K").sum() / len(higher_education)) * 100,
        1
    )

    lower_education_rich = round(
        (lower_education["salary"].eq(">50K").sum() / len(lower_education)) * 100,
        1
    )

    # What is the minimum number of hours a person works per week?
    min_work_hours = df["hours-per-week"].min()

    # What percentage of the people who work the minimum number of hours per week have a salary of >50K?
    min_workers = df[df["hours-per-week"] == min_work_hours]
    num_min_workers = len(min_workers)

    rich_percentage = round(
        (min_workers["salary"].eq(">50K").sum() / num_min_workers) * 100,
        1
    )

    # What country has the highest percentage of people that earn >50K?
    country_salary_counts = df.groupby("native-country")["salary"].value_counts(normalize=True)
    rich_country_percentages = country_salary_counts.loc[:, ">50K"] * 100

    highest_earning_country = rich_country_percentages.idxmax()
    highest_earning_country_percentage = round(rich_country_percentages.max(), 1)

    # Identify the most popular occupation for those who earn >50K in India.
    top_IN_occupation = (
        df[(df["native-country"] == "India") & (df["salary"] == ">50K")]
        ["occupation"]
        .value_counts()
        .idxmax()
    )

    # DO NOT MODIFY BELOW THIS LINE

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        "race_count": race_count,
        "average_age_men": average_age_men,
        "percentage_bachelors": percentage_bachelors,
        "higher_education_rich": higher_education_rich,
        "lower_education_rich": lower_education_rich,
        "min_work_hours": min_work_hours,
        "rich_percentage": rich_percentage,
        "highest_earning_country": highest_earning_country,
        "highest_earning_country_percentage": highest_earning_country_percentage,
        "top_IN_occupation": top_IN_occupation
    }
