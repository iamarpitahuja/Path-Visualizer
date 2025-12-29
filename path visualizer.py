import matplotlib.pyplot as plt
import matplotlib.patches as patches

# VEX Field Dimensions (Inches)
FIELD_SIZE = 144
HALF_FIELD = FIELD_SIZE / 2

# Coordinates extracted from the user's code
# (X, Y, Description)
path_points = [
    (-50, 17.5, "Start"),
    (-48, 46, "Move 1"),
    (-65, 47, "Score TL"), # Approximate turn point for interaction
    (-42, 64, "Align Top"),
    (30, 64, "Cross Top"),
    (42, 51, "Align TR"),
    (20, 49.5, "Intake TR"),
    (45, 49, "Score TR"),
    (25, 49, "Back TR"),
    (17, 26, "Mid Approach"),
    (17.5, -25, "Cross Mid"),
    (9, -13, "Ladder/Mid"),
    (37, -45, "Align BR"),
    (65, -45, "Score BR"), # Approximate turn point
    (36, -62, "Align Bot"),
    (-24, -63.5, "Cross Bot"),
    (-51, -49, "Align BL"),
    (-20, -49, "Intake BL"),
    (-55, -49, "Score BL"),
    (-32, -49, "Back BL"),
    (-71, -28, "Park")
]

# Separate X and Y for plotting
x_vals = [p[0] for p in path_points]
y_vals = [p[1] for p in path_points]

# Create the plot
fig, ax = plt.subplots(figsize=(10, 10))

# Set field limits
ax.set_xlim(-HALF_FIELD, HALF_FIELD)
ax.set_ylim(-HALF_FIELD, HALF_FIELD)
ax.set_aspect('equal')

# Draw Field Perimeter
field_perimeter = patches.Rectangle((-72, -72), 144, 144, linewidth=3, edgecolor='#333333', facecolor='#f0f0f0', zorder=0)
ax.add_patch(field_perimeter)

# Draw Grid Lines (Tile divisions - 24 inches approx)
for i in range(-72, 73, 24):
    ax.axhline(i, color='#cccccc', linestyle='--', linewidth=0.5, zorder=1)
    ax.axvline(i, color='#cccccc', linestyle='--', linewidth=0.5, zorder=1)

# Plot the path
ax.plot(x_vals, y_vals, color='blue', linewidth=2, linestyle='-', marker='o', markersize=4, label='Robot Path', zorder=2)

# Mark Start and End
ax.plot(x_vals[0], y_vals[0], marker='s', color='green', markersize=10, label='Start', zorder=3)
ax.plot(x_vals[-1], y_vals[-1], marker='X', color='red', markersize=10, label='End', zorder=3)

# Annotate specific key zones based on logic
annotations = [
    (-60, 47, "Top Left\nScore"),
    (40, 55, "Top Right\nScore"),
    (0, -10, "Middle\nInteract"),
    (55, -50, "Bot Right\nScore"),
    (-60, -50, "Bot Left\nScore")
]

for ax_x, ax_y, text in annotations:
    ax.text(ax_x, ax_y, text, fontsize=9, ha='center', va='center', fontweight='bold', color='darkred', zorder=4)

# Labels and Title
ax.set_title('VEX V5 Auto Route Visualization (Extracted from Code)', fontsize=14)
ax.set_xlabel('X Position (Inches)')
ax.set_ylabel('Y Position (Inches)')
ax.legend()
ax.grid(False) # Custom grid used above

# Show plot
plt.tight_layout()
plt.show()