def get_daily_temp_swing(weather_day_tuple):
    max_tem = weather_day_tuple[1]
    min_tem = weather_day_tuple[2]
    difference = max_tem- min_tem
    return difference

def find_day_with_largest_swing(weather_data):
    largest_swing = -1
    day_with_largest_swing = ''
    for record in weather_data:
        swing = get_daily_temp_swing(record)
        if swing > largest_swing:
            largest_swing = swing
            day_with_largest_swing = record[0]

    return day_with_largest_swing
        
def count_days_above_precip(weather_data, threshold):
    num_heavy_rain_days = 0
    for record in weather_data:
        if record[3] > threshold:
            num_heavy_rain_days += 1
    return num_heavy_rain_days

def get_monthly_summary(weather_data):
    unique_months = []
    result = []

    for i in range(len(weather_data)):
        day = weather_data[i]
        month = day[0][:7]
        if month not in unique_months:
            unique_months.append(month)

    for i in range(len(unique_months)):
        month = unique_months[i]
        max_sum = 0
        precip_sum = 0 
        num_days_in_month = 0
        for j in range(len(weather_data)):
            day = weather_data[j]
            current_month = day[0][0:7]
            if current_month == month:
                max_sum += day[1]
                precip_sum += day[3]
                num_days_in_month += 1
        if num_days_in_month > 0:
            avg_max_temp = max_sum/num_days_in_month
        else:
            avg_max_temp = 0
            
        total_precip = precip_sum
        result.append((month, avg_max_temp, total_precip))
    result.sort()
    return result 

def analyze_weather(weather_data):
    day_with_largest_swing = find_day_with_largest_swing(weather_data)
    num_rain_days = count_days_above_precip(weather_data, 10.0)
    monthly_summary = get_monthly_summary(weather_data)
    return (day_with_largest_swing, num_rain_days, monthly_summary)

weather_data = [
    ('2023-10-01', 22, 10, 5.5),   # Swing: 12
    ('2023-10-02', 25, 11, 0.0),   # Swing: 14
    ('2023-10-03', 24, 15, 12.0),  # Swing: 9
    ('2023-11-01', 18, 7, 2.5),    # Swing: 11
    ('2023-11-02', 15, 6, 15.5),   # Swing: 9
    ('2023-11-03', 16, 9, 8.0)    # Swing: 7
]

print(analyze_weather(weather_data))