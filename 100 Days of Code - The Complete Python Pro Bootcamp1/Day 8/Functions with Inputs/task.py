age = input("What is your age?")
age_as_int = int(age)
age_in_week = int(age * 52)
remaining_age = int(4696)


def life_in_weeks(age_as_int):
    print(remaining_age - age_in_week)


life_in_weeks(age)