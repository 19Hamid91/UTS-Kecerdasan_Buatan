def down_slope(x, x_min, x_max):
    """Kurva turun (untuk Poor/Bad/Low)"""
    if x <= x_min: return 1.0
    elif x >= x_max: return 0.0
    else: return (x_max - x) / (x_max - x_min)

def up_slope(x, x_min, x_max):
    """Kurva naik (untuk Good/Excellent/High)"""
    if x <= x_min: return 0.0
    elif x >= x_max: return 1.0
    else: return (x - x_min) / (x_max - x_min)

food_score = 7
service_score = 3

print(f"--- Input Data ---")
print(f"Food Quality: {food_score}")
print(f"Service Quality: {service_score}")

food_bad = down_slope(food_score, 0, 5)
food_good = up_slope(food_score, 5, 10)

service_poor = down_slope(service_score, 0, 5)
service_exc = up_slope(service_score, 5, 10)

print(f"\n--- Fuzzification ---")
print(f"Food Bad: {food_bad}, Food Good: {food_good}")
print(f"Service Poor: {service_poor}, Service Excellent: {service_exc}")

alpha1 = max(service_poor, food_bad)

alpha2 = min(service_exc, food_good)

print(f"\n--- Inferensi (Rules) ---")
print(f"Rule 1 (Tip Low) strength: {alpha1}")
print(f"Rule 2 (Tip High) strength: {alpha2}")

numerator = 0   
denominator = 0 

step = 0.1
x = 0
while x <= 20:
    mu_low_curve = down_slope(x, 0, 10)
    mu_low_final = min(mu_low_curve, alpha1)

    mu_high_curve = up_slope(x, 10, 20)
    mu_high_final = min(mu_high_curve, alpha2)

    mu_aggregate = max(mu_low_final, mu_high_final)

    numerator += x * mu_aggregate
    denominator += mu_aggregate
    
    x += step

if denominator == 0:
    tip_result = 0
else:
    tip_result = numerator / denominator

print(f"\n--- Defuzzification ---")
print(f"Tip yang harus diberikan: {tip_result:.2f}%")