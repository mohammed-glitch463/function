
def calculate_split_bill(total_bill, number_of_people, tip_percentage):
    total_with_tip = total_bill + (total_bill * tip_percentage / 100)
    each_person = total_with_tip / number_of_people
    return each_person
print(calculate_split_bill(300000, 4, 10))





def calculate_overtime_salary(base_salary, total_hours_worked):
    if total_hours_worked > 40:
        overtime_hours = total_hours_worked - 40
        overtime_pay = overtime_hours * 50000
        final_salary = base_salary + overtime_pay
    else:
        final_salary = base_salary
    return final_salary
print(calculate_overtime_salary(5000000, 45))






def format_address(street, city, province, postal_code):
    formatted = f"Street: {street}, City: {city}, {province} ({postal_code})"
    return formatted
print(format_address("Jl. Merdeka", "Bandung", "West Java", "40123"))






def convert_minutes(number_of_episodes, duration_per_episode):
    total_minutes = number_of_episodes * duration_per_episode
    hours = total_minutes // 60
    remaining_minutes = total_minutes % 60
    return hours, remaining_minutes
print(convert_minutes(5, 45))







def check_discount(total_price, ticket_quantity, coupon_code):
    if coupon_code == "NONTONSERU" and ticket_quantity >= 2:
        total_price -= 15000
    return total_price
print(check_discount(100000, 2, "NONTONSERU"))







def is_passed(student_score, passing_score):
    return student_score >= passing_score
print(is_passed(80, 75))







def create_username(full_name, birth_year):
    first_name = full_name.split()[0].lower()
    last_two_digits = str(birth_year)[-2:]
    username = first_name + last_two_digits
    return username
print(create_username("John Doe", 1998))






def estimate_arrival(distance_km, weather_condition):
    total_time = distance_km * 3
    if weather_condition == "rainy":
        total_time += 10
    return total_time
print(estimate_arrival(8, "rainy"))






def validate_tweet(input_text):
    if len(input_text) <= 140:
        return input_text
    else:
        return input_text[:140] + "..."
print(validate_tweet("mohammed abduljabbar"))







def calculate_loyalty_points(total_transaction, member_status):
    if member_status == False:
        return 0

    points = total_transaction // 20000
    return points
print(calculate_loyalty_points(250000, True))