import math

# --- Simulation Parameters (An AI assistant could help define these based on a scenario description) ---
initial_velocity = 50.0  # m/s
launch_angle_degrees = 45.0 # degrees
gravity = 9.81           # m/s^2 (Standard gravity on Earth)
time_step = 0.1          # seconds, for simulation granularity
max_simulation_time = 15.0 # seconds, to prevent infinite loops for certain parameters

# Convert launch angle from degrees to radians for trigonometric functions
launch_angle_radians = math.radians(launch_angle_degrees)

# Calculate initial velocity components (An AI assistant could derive these kinematic formulas)
initial_vx = initial_velocity * math.cos(launch_angle_radians)
initial_vy = initial_velocity * math.sin(launch_angle_radians)

print(f"--- Projectile Motion Simulation ---")
print(f"Initial Velocity: {initial_velocity} m/s")
print(f"Launch Angle: {launch_angle_degrees}°")
print(f"Gravity: {gravity} m/s^2")
print(f"Time Step: {time_step} s\n")

print(f"{'Time (s)':<10} {'X Position (m)':<15} {'Y Position (m)':<15}")
print(f"{'----------':<10} {'---------------':<15} {'---------------':<15}")

current_time = 0.0
x_position = 0.0
y_position = 0.0
max_height = 0.0
range_distance = 0.0

# Simulation loop (An AI assistant could help optimize this loop or suggest more advanced numerical solvers)
while y_position >= 0 or current_time == 0:
    # Calculate positions using standard kinematic equations (AI could generate these equations from physics principles)
    x_position = initial_vx * current_time
    y_position = (initial_vy * current_time) - (0.5 * gravity * current_time**2)

    # Ensure y_position doesn't go negative if it just hit the ground
    if y_position < 0 and current_time > 0:
        y_position = 0.0 # Snap to ground level

    print(f"{current_time:<10.2f} {x_position:<15.2f} {y_position:<15.2f}")

    if y_position > max_height:
        max_height = y_position

    # Check if the projectile has hit the ground (y_position is 0 and time is not initial)
    if y_position == 0.0 and current_time > 0:
        range_distance = x_position
        break # End simulation once it hits the ground

    current_time += time_step

    # Safety break for simulations that might not hit the ground within reasonable time
    if current_time > max_simulation_time:
        print("\nSimulation reached maximum time limit.")
        break

print(f"\n--- Simulation Summary ---")
print(f"Maximum Height Reached: {max_height:.2f} m")
print(f"Total Range: {range_distance:.2f} m")
# An AI assistant could suggest further analysis (e.g., velocity at impact) or visualization of this data (e.g., plotting the trajectory).
