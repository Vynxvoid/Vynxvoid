from base64 import b64encode
from pathlib import Path
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)

panel_path = ROOT / "assets/info-panel.svg"
image_path = ROOT / "assets/ascii-art.png"
output_path = ROOT / "assets/profile-layout.svg"
layout_width = 2000
panel_width = 500
panel_height = 360
image_width = layout_width - panel_width

panel = ET.parse(panel_path).getroot()
panel.set("x", "0")
panel.set("y", "0")
panel.set("width", str(panel_width))
panel.set("height", str(panel_height))

layout = ET.Element(
    f"{{{SVG_NS}}}svg",
    {
        "width": str(layout_width),
        "height": str(panel_height),
        "viewBox": f"0 0 {layout_width} {panel_height}",
        "role": "img",
        "aria-labelledby": "layout-title",
    },
)
title = ET.SubElement(layout, f"{{{SVG_NS}}}title", {"id": "layout-title"})
title.text = "VinayakMohakud profile information and color ASCII art"
layout.append(panel)

image_data = b64encode(image_path.read_bytes()).decode("ascii")
ET.SubElement(
    layout,
    f"{{{SVG_NS}}}image",
    {
        "x": str(panel_width),
        "y": "0",
        "width": str(image_width),
        "height": str(panel_height),
        "preserveAspectRatio": "xMidYMid slice",
        "href": f"data:image/png;base64,{image_data}",
    },
)

ET.ElementTree(layout).write(output_path, encoding="utf-8", xml_declaration=True)
