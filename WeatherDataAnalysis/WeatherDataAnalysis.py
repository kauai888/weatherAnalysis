import csv
from collections import defaultdict

# Read weather data from CSV file
def read_weather_data(file_path):
    weather_data = defaultdict(list)
    with open(file_path, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            date = row['Date']
            temperature = float(row['Temperature'])
            weather_data['dates'].append(date)
            weather_data['temperatures'].append(temperature)
    return weather_data

# Calculate average temperature
def calculate_average_temperature(temperatures):
    return sum(temperatures) / len(temperatures)

# Find highest and lowest temperatures
def find_extreme_temperatures(temperatures):
    highest = max(temperatures)
    lowest = min(temperatures)
    return highest, lowest

# Main function to analyze weather data
def analyze_weather_data(file_path):
    weather_data = read_weather_data(file_path)
    temperatures = weather_data['temperatures']
    
    average_temp = calculate_average_temperature(temperatures)
    highest_temp, lowest_temp = find_extreme_temperatures(temperatures)
    
    print(f"Average Temperature: {average_temp:.2f}")
    print(f"Highest Temperature: {highest_temp:.2f}")
    print(f"Lowest Temperature: {lowest_temp:.2f}")

# Example usage
file_path = 'weather_data.csv'
analyze_weather_data(file_path)
