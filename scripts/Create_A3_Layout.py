import arcpy
import os
from datetime import datetime

p = arcpy.mp.ArcGISProject("CURRENT")

# Existing presentation maps
map_names = [
    "01_Healthcare_Travel_Time",
    "02_LGA_Healthcare_Accessibility",
    "03_Closest_Facility_Routes"
]

maps = {m.name: m for m in p.listMaps()}

for name in map_names:
    if name not in maps:
        raise RuntimeError("Map not found: " + name)

# Create a new A3 landscape layout
layout_name = "Healthcare_Travel_Time_Lagos_A3"

if p.listLayouts(layout_name):
    layout_name += "_" + datetime.now().strftime("%H%M%S")

lyt = p.createLayout(
    420, 297, "MILLIMETER", layout_name
)

# Design colours
DARK = "#173D38"
WHITE = "#FFFFFF"
PANEL = "#F4F7F4"
INK = "#34463C"
MUTED = "#52645B"
GREEN = "#60A85B"
ORANGE = "#DC704C"

def rgb(hexcode):
    h = hexcode.lstrip("#")
    return [int(h[i:i+2], 16) for i in (0, 2, 4)] + [100]

def rectangle(x, y, w, h):
    coords = [
        (x, 297-y),
        (x+w, 297-y),
        (x+w, 297-y-h),
        (x, 297-y-h),
        (x, 297-y)
    ]
    return arcpy.Polygon(
        arcpy.Array([arcpy.Point(a, b) for a, b in coords])
    )

def box(x, y, w, h, colour, name):
    e = p.createGraphicElement(
        lyt, rectangle(x, y, w, h), name=name
    )
    d = e.getDefinition("V3")

    c = arcpy.cim.CreateCIMObjectFromClassName(
        "CIMRGBColor", "V3"
    )
    c.values = rgb(colour)

    fill = arcpy.cim.CreateCIMObjectFromClassName(
        "CIMSolidFill", "V3"
    )
    fill.enable = True
    fill.color = c

    d.graphic.symbol.symbol.symbolLayers = [fill]
    e.setDefinition(d)
    return e

def text(x, y, value, size=9, colour=INK, bold=False):
    e = p.createTextElement(
        lyt,
        arcpy.Point(x, 297-y),
        "POINT",
        value,
        size,
        "Arial",
        "Bold" if bold else "Regular"
    )

    d = e.getDefinition("V3")
    d.graphic.symbol.symbol.symbol.symbolLayers[0].color.values = rgb(colour)
    e.setDefinition(d)

    e.setAnchor("TOP_LEFT_CORNER")
    e.elementPositionX = x
    e.elementPositionY = 297-y
    return e

def mapframe(x, y, w, h, map_name, frame_name):
    m = maps[map_name]

    mf = lyt.createMapFrame(
        rectangle(x, y, w, h),
        m,
        frame_name
    )

    boundaries = m.listLayers("Lagos_State_Boundary_UTM31N")

    if boundaries:
        extent = mf.getLayerExtent(
            boundaries[0], False, False
        )
        mf.camera.setExtent(extent)
        mf.camera.scale *= 1.08
    else:
        mf.camera.setExtent(m.defaultCamera.getExtent())

    mf.camera.heading = 0
    return mf

# HEADER
box(8, 8, 404, 28, DARK, "Header")

text(
    16, 12,
    "HEALTHCARE TRAVEL-TIME ACCESSIBILITY",
    25, WHITE, True
)

text(
    16, 25,
    "LAGOS STATE, NIGERIA  |  NETWORK-BASED SPATIAL ANALYSIS",
    11, "#D0E5D9"
)

# KEY PERFORMANCE INDICATORS
indicators = [
    ("492", "Located healthcare facilities"),
    ("87,153", "Driving-road features"),
    ("32.73%", "Within 30-minute coverage"),
    ("67.27%", "Outside modelled coverage")
]

for i, (value, label) in enumerate(indicators):
    x = 8 + i * 102
    box(x, 41, 98, 26, PANEL, "KPI_" + str(i))
    text(x+6, 44, value, 27, DARK, True)
    text(x+6, 57, label, 10, MUTED)

# MAP 01 - SERVICE AREAS
box(8, 73, 250, 126, PANEL, "Service_Area_Panel")

text(
    14, 76,
    "01 / HEALTHCARE TRAVEL TIME",
    16, DARK, True
)

mf1 = mapframe(
    14, 88, 238, 79,
    map_names[0], "Travel_Time_Map_Frame"
)

# Travel-time legend
travel_legend = [
    ("0-5 min", "#17653B"),
    ("5-10 min", "#60A85B"),
    ("10-15 min", "#C7D96A"),
    ("15-30 min", "#F1C75B"),
    ("Outside", "#DC704C")
]

for i, (label, colour) in enumerate(travel_legend):
    x = 15 + i * 47
    box(x, 173, 9, 5, colour, "Time_Legend_" + str(i))
    text(x+11, 173, label, 9)

text(15, 183, "Modelled geographical coverage; includes water bodies.", 9, MUTED)

box(15, 191, 3, 3, "#963E79", "Facility_Legend")
text(20, 189, "Mapped healthcare facilities", 9)

# MAP 02 - LGA COVERAGE
box(264, 73, 148, 62, PANEL, "LGA_Panel")

text(
    270, 76,
    "02 / LGA ACCESSIBILITY",
    14, DARK, True
)

mf2 = mapframe(
    270, 88, 136, 33,
    map_names[1], "LGA_Accessibility_Map_Frame"
)

lga_legend = [
    ("0-20%", "#DC704C"),
    (">20-40%", "#E7B84B"),
    (">40-60%", "#C7D96A"),
    (">60-80%", "#60A85B"),
    (">80-100%", "#17653B")
]

for i, (label, colour) in enumerate(lga_legend):
    x = 270 + i * 27
    box(x, 125, 5, 4, colour, "LGA_Legend_" + str(i))
    text(x+6, 124, label, 7)

# MAP 03 - CLOSEST FACILITY
box(264, 140, 148, 59, PANEL, "Routes_Panel")

text(
    270, 143,
    "03 / CLOSEST FACILITY ROUTES",
    14, DARK, True
)

mf3 = mapframe(
    270, 155, 136, 34,
    map_names[2], "Closest_Facility_Map_Frame"
)

box(270, 192, 3, 3, "#2166AC", "Origin_Symbol")
text(275, 190, "Sample origin", 8)

box(310, 193, 8, 1, "#D62828", "Route_Symbol")
text(320, 190, "Route", 8)

box(353, 192, 3, 3, "#963E79", "Healthcare_Symbol")
text(358, 190, "Facility", 8)

# JOURNEY TIME CHART
box(8, 204, 198, 68, PANEL, "Journey_Chart")

text(
    14, 207,
    "ESTIMATED SAMPLE JOURNEY TIMES",
    14, DARK, True
)

journeys = [
    ("Alimosho", 1.261721),
    ("Agege", 5.282793),
    ("Badagry", 12.151424),
    ("Ikorodu", 17.068702),
    ("Ibeju Lekki", 29.084726),
    ("Epe", 51.336484)
]

for i, (name, minutes) in enumerate(journeys):
    y = 219 + i * 7.4
    colour = ORANGE if minutes > 30 else GREEN

    text(14, y, name, 10)
    box(
        55, y+0.5, minutes*2.2, 4.5,
        colour, "Journey_Bar_" + name
    )

    text(
        58 + minutes*2.2,
        y,
        f"{minutes:.1f}",
        9, INK, True
    )

# 30-minute threshold
box(121, 218, 0.4, 43, DARK, "30_Minute_Threshold")
text(111, 262, "30 min", 8, DARK)
text(14, 265, "Illustrative origins, not LGA average travel times.", 8, MUTED)

# FINDINGS AND METHODOLOGY
box(212, 204, 200, 68, PANEL, "Findings_Panel")

text(
    218, 207,
    "FINDINGS, METHODS & LIMITATIONS",
    14, DARK, True
)

notes = [
    "Study area: 3,760.19 km²",
    "Within 30 minutes: 1,230.89 km²",
    "Outside coverage: 2,529.31 km²",
    "20 LGAs assessed using a custom road network.",
    "Assumed driving speeds and mapped one-way restrictions.",
    "No live traffic; healthcare data may be incomplete.",
    "Irede Primary Health Centre excluded (unlocated).",
    "Geographical area coverage, not population coverage."
]

for i, note in enumerate(notes):
    text(218, 217+i*6.1, note, 10)

# FOOTER
box(8, 278, 404, 11, DARK, "Footer")

text(
    14, 281,
    "OPENSTREETMAP  |  GEOBOUNDARIES  |  WGS 84 / UTM ZONE 31N",
    9, WHITE
)

text(350, 281, "DECEMBER 2026", 9, WHITE, True)

# SAVE THE LAYOUT AND EXPORT PAGX
output_folder = os.path.dirname(p.filePath)

pagx_path = os.path.join(
    output_folder,
    layout_name + ".pagx"
)

lyt.exportToPAGX(pagx_path)
p.save()
lyt.openView()

print("A3 layout created successfully.")
print("PAGX file saved to:")
print(pagx_path)
