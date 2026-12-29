"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

# Real vectors of the model, 768 numbers each. Of these, the plane shows the two directions in which the
# notes differ most (principal components). Name, right, up.
NOTES = [
    ("Beer garden", 0.30, -0.01, "green"), ("Café on the roof", 0.18, -0.41, "green"),
    ("Terrace in winter", -0.04, -0.27, "green"), ("Café à Lyon", 0.20, -0.30, "green"), ("Wine bar", 0.27, -0.21, "green"),
    ("Dentist", -0.29, -0.08, "gray"), ("Knee", -0.39, 0.09, "gray"), ("Main water valve", -0.20, 0.06, "gray"),
    ("Heating", -0.09, -0.05, "gray"), ("Router", -0.28, -0.01, "gray"), ("Power cut", -0.04, 0.14, "gray"),
    ("Garden plan", 0.28, 0.08, "gray"), ("Tomatoes", 0.13, 0.14, "gray"), ("Pumpkin soup", 0.22, 0.39, "yellow"),
    ("Grüne Soße", 0.21, 0.38, "yellow"), ("Terrace boards", 0.05, 0.08, "gray"), ("Bicycle", -0.29, 0.15, "gray"),
    ("Car", -0.21, -0.17, "gray"),
]
COLORS = {"green": "#2f6b3a", "yellow": "#8a5a00", "gray": "#64748b"}


def place(right, up):
    return 380 + right * 780, 225 - up * 430


pic = Drawing(760, 440, "Notes as points on a plane",
              "Eighteen notes as points. The two recipes lie together at the top. Beer garden, wine bar and the cafés lie together at the "
              "bottom right. Dentist, router, knee, bicycle and car lie on the left. The question about the place with the terrace by the water "
              "lies in the middle, on the side of the cafés and the terraces.")
for name, right, up, color in NOTES:
    x, y = place(right, up)
    pic.raw(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="{COLORS[color]}"/>')
    if name == "Grüne Soße":  # its neighbor stands on the right
        pic.text(x - 12, y + 5, name, anchor="end", size=14)
    else:
        pic.text(x + 12, y + 5, name, anchor="start", size=14)
x, y = place(0.03, -0.11)
pic.raw(f'<rect x="{x - 7:.0f}" y="{y - 7:.0f}" width="14" height="14" fill="#9b2c1f"/>')
pic.text(x + 14, y + 5, "\"the place with the terrace by the water?\"", anchor="start", size=14, bold=True, color="red")
pic.save("meaning.svg")
