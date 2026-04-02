import time
import pandas as pd
import numpy as np

###############################
# Analyze your bikeshare data #
###############################

# This data is not included in the Git-Repo. Eventually you have to change the CITY_DATA.
CITY_DATA = { 'chicago': 'chicago.csv',
              'new york city': 'new_york_city.csv',
              'washington': 'washington.csv' }
months = ['january', 'february', 'march', 'april', 'may', 'june', 'all']
weekdays = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday', 'all']

def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.

    Returns:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    """
    print('Hello! Let\'s explore some US bikeshare data!')   
    # get user input for city (chicago, new york city, washington). HINT: Use a while loop to handle invalid inputs
    while True:
        print(f"Available cities: {', '. join(CITY_DATA.keys())}")
        city = input('Please type the town name: ').lower()
        if city in CITY_DATA.keys():
            print('Selected city: ' + city.capitalize())
            break
        else:
            print('Invalid input, try again.')
                

    # get user input for month (all, january, february, ... , june)
    while True:
        print(f"Available months: {', '. join(months)}")
        month  = input('Please type a month: ').lower()
        if month in months:
            print('Selected month: ' + month.capitalize())
            break
        else:
            print('Invalid input, try again.')     

    # get user input for day of week (all, monday, tuesday, ... sunday)
    
    while True:
        print(f"Available weekdays: {', '. join(weekdays)}")
        day  = input('Please type a weekday: ').lower()
        if day in weekdays:
            print('Selected weekday: ' + day.capitalize())
            break
        else:
            print('Invalid input, try again.')    

    print('-'*40)
    return city, month, day


def load_data(city, month, day):
    """
    Loads data for the specified city and filters by month and day if applicable.

    Args:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    Returns:
        df - Pandas DataFrame containing city data filtered by month and day
    """
    df = pd.read_csv(CITY_DATA[city])
    df['Start Time'] = pd.to_datetime(df['Start Time'])
    df['month'] = df['Start Time'].dt.month
    df['weekday'] = df['Start Time'].dt.day_name()
    if month != 'all':
        month = months.index(month) + 1
        df = df[df['month'] == month]
    if day != 'all':
        df = df[df['weekday'] == day.title()]
    return df


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""

    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    # display the most common month
    print(f"The most common month is:       {months[df['month'].value_counts().idxmax() - 1].capitalize() }.\n")

    # display the most common day of week
    print(f"The most common weekday is:     {df['weekday'].value_counts().idxmax().capitalize() }.\n")

    # display the most common start hour
    print(f"The most common start hour is:  {df['Start Time'].dt.hour.value_counts().idxmax() }.\n")

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    # display most commonly used start station
    print(f"The most common start station is:           {df['Start Station'].value_counts().idxmax() }.\n")

    # display most commonly used end station
    print(f"The most common end station is:             {df['End Station'].value_counts().idxmax() }.\n")


    # display most frequent combination of start station and end station trip
    df['Station Combination'] = df['Start Station'] + ' -> ' + df['End Station']
    print(f"The most common station combination is:     {df['Station Combination'].value_counts().idxmax() }.\n")



    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()
    
    # display total trips
    print(f"The total number of trips is:   {len(df)}.\n")   
    # display total travel time
    total_time_s = df['Trip Duration'].sum()
    dd = total_time_s // (24 * 3600)
    hh = total_time_s % (24 * 3600) // 3600
    mm = (total_time_s % 3600) // 60
    ss = total_time_s % 60
    print(f"The total travel time is:       {int(dd)} days, {int(hh)} hours, {int(mm)} minutes and {int(ss)} seconds.\n")

    # display mean travel time
    total_time_s = df['Trip Duration'].mean()    
    mm = (total_time_s % 3600) // 60
    ss = total_time_s % 60    
    print(f"The mean travel time is:        {int(mm)} minutes and {int(ss)} seconds.\n")

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def user_stats(df):
    """Displays statistics on bikeshare users."""

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    # Display counts of user types
    print(df['User Type'].value_counts().to_string())

    # Display counts of gender
    print('\n')
    try:
        print(df['Gender'].value_counts().to_string())
    except:
        print('No gender information available!')

    # Display earliest, most recent, and most common year of birth
    print('\n')
    try:
        print(f"Year of birth (oldest user): {int(df['Birth Year'].dropna(axis=0).min())}.\n")
        print(f"Year of birth (most recent): {int(df['Birth Year'].dropna(axis=0).max())}.\n")
        print(f"Year of birth (most common): {int(df['Birth Year'].dropna(axis=0).value_counts().idxmax())}.\n")
    except:
        print('No age information available!')
    
    
    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)

# Display the first 5 rows of the data
def print_raw_data(df):
    i = 0
    while True:
        # Ask User for input
        printer = input('Do you want to see 5 lines of raw data? Enter yes or no.\n').lower()
        if printer == 'no':
            print('\nYou selected no.\n')
            break
        elif printer == 'yes':
            # Check if more than 5 rows remaining
            if i <= len(df) - 5:
                # print the next 5 rows
                # Source: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.iloc.html
                print(df.iloc[i:i+5].to_string())
                i += 5
            else:
                # print the remaining rows and leave the function
                print(df.iloc[i:].to_string())
                print('\nNo more data to display. -> Leaving raw data printer.\n')
                break
        else:
            # catch wrong input
            print('Invalid input, try again.') 
            
def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df)
        print_raw_data(df)
        print('\nWould you like to restart? Enter yes or no.\n')
        restart = input().lower()
        if restart.lower() != 'yes':
            print('\nYou selected no -> Leaving the program.\n')
            break


if __name__ == "__main__":
	main()
