#!/usr/bin/env python3
"""
Build the unified IT & Mathematics SVG Block Library in public/blocks/:
  - public/blocks/svg/<id>.svg   (56 standalone flat-vector SVGs across IT, CS, AI & Math)
  - public/blocks/sprites.svg    (single SVG <symbol id="blk-<id>"> sprite sheet)
  - public/blocks/blocks.js      (browser helper window.CourseBlocks & window.HWBlocks alias)
  - public/blocks/index.html     (interactive visual catalog, category filter & 1-click copier)
  - public/blocks/README.md      (usage guide)

Unified flat-vector pedagogical visual language across the entire Self-Learning ecosystem:
emerald PCB/math accent (#0F5132 / #10B981), dark slate cards (#1E293B / #0F172A),
crisp graph-paper light surfaces (#F8FAFC / #FFFFFF), and semantic accents (blue, amber, violet, rose).
"""

import html
import json
import pathlib
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "blocks"
SVG_DIR = OUT / "svg"

T = {
    "bg_dark": "#1E293B",
    "bg_darker": "#0F172A",
    "bg_sub": "#334155",
    "stroke_dark": "#475569",
    "stroke_mid": "#64748B",
    "stroke_light": "#94A3B8",
    "pcb": "#0F5132",
    "emerald": "#10B981",
    "emerald_soft": "#34D399",
    "blue": "#2563EB",
    "blue_soft": "#93C5FD",
    "amber": "#D97706",
    "amber_soft": "#FDE68A",
    "rose": "#E11D48",
    "rose_soft": "#FDA4AF",
    "violet": "#7C3AED",
    "violet_soft": "#C4B5FD",
    "light_fill": "#F8FAFC",
    "white": "#FFFFFF",
    "metal": "#E2E8F0",
    "metal_mid": "#CBD5E1",
    "text_light": "#F8FAFC",
    "text_muted": "#94A3B8",
    "text_dark": "#0F172A",
}


def fan_svg(cx, cy, r, stroke="#64748B", blade="#475569"):
    return f'''
    <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{stroke}" stroke-width="2.5" stroke-dasharray="6 4"/>
    <circle cx="{cx}" cy="{cy}" r="{r*0.76:.1f}" fill="{T['bg_darker']}" opacity="0.35"/>
    <g fill="{blade}" transform="translate({cx},{cy})">
      <ellipse cx="0" cy="-{r*0.42:.1f}" rx="{r*0.18:.1f}" ry="{r*0.32:.1f}" transform="rotate(0)"/>
      <ellipse cx="0" cy="-{r*0.42:.1f}" rx="{r*0.18:.1f}" ry="{r*0.32:.1f}" transform="rotate(72)"/>
      <ellipse cx="0" cy="-{r*0.42:.1f}" rx="{r*0.18:.1f}" ry="{r*0.32:.1f}" transform="rotate(144)"/>
      <ellipse cx="0" cy="-{r*0.42:.1f}" rx="{r*0.18:.1f}" ry="{r*0.32:.1f}" transform="rotate(216)"/>
      <ellipse cx="0" cy="-{r*0.42:.1f}" rx="{r*0.18:.1f}" ry="{r*0.32:.1f}" transform="rotate(288)"/>
      <circle cx="0" cy="0" r="{r*0.20:.1f}" fill="{T['metal_mid']}"/>
    </g>'''


def pins_h(x_start, y, count, step, h=6, w=4, color="#C99A3C"):
    return "".join(
        f'<rect x="{x_start + i*step}" y="{y}" width="{w}" height="{h}" rx="1" fill="{color}"/>'
        for i in range(count)
    )


def pins_v(x, y_start, count, step, w=6, h=4, color="#C99A3C"):
    return "".join(
        f'<rect x="{x}" y="{y_start + i*step}" width="{w}" height="{h}" rx="1" fill="{color}"/>'
        for i in range(count)
    )


# 56 blocks across IT (Hardware, Systems, Peripherals, Network/Cloud, CS/AI/Security) and Math (Calculus, Linear Algebra, Probability, Discrete, Geometry)
BLOCKS = [
    # ==================== 1. HARDWARE COMPUTE ====================
    ("cpu", "compute", "CPU (Bộ xử lý trung tâm)", "CPU (Processor)", 160, 160, f'''
      {pins_h(34, 8, 8, 12)}{pins_h(34, 146, 8, 12)}{pins_v(8, 34, 8, 12)}{pins_v(146, 34, 8, 12)}
      <rect x="16" y="16" width="128" height="128" rx="16" fill="{T['bg_dark']}" stroke="{T['emerald']}" stroke-width="2.5"/>
      <rect x="30" y="30" width="100" height="100" rx="10" fill="{T['bg_darker']}" stroke="{T['stroke_dark']}" stroke-width="1.5"/>
      <rect x="38" y="38" width="38" height="38" rx="6" fill="{T['bg_sub']}" stroke="{T['emerald']}" stroke-width="1.4"/>
      <rect x="84" y="38" width="38" height="38" rx="6" fill="{T['bg_sub']}" stroke="{T['blue']}" stroke-width="1.4"/>
      <rect x="38" y="84" width="84" height="38" rx="6" fill="{T['bg_sub']}" stroke="{T['amber']}" stroke-width="1.4"/>
      <text x="57" y="61" text-anchor="middle" fill="{T['emerald_soft']}" font-size="11" font-weight="700" font-family="ui-monospace,monospace">ALU</text>
      <text x="103" y="61" text-anchor="middle" fill="{T['blue_soft']}" font-size="11" font-weight="700" font-family="ui-monospace,monospace">CU</text>
      <text x="80" y="107" text-anchor="middle" fill="{T['amber_soft']}" font-size="11" font-weight="700" font-family="ui-monospace,monospace">L1/L2 CACHE</text>'''),

    ("gpu", "compute", "GPU (Card đồ họa PCIe)", "GPU (Graphics Card)", 280, 120, f'''
      <rect x="6" y="20" width="8" height="84" rx="2" fill="{T['metal_mid']}" stroke="{T['stroke_mid']}" stroke-width="1.5"/>
      <rect x="14" y="14" width="256" height="84" rx="14" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="2"/>
      <rect x="40" y="98" width="110" height="10" rx="2" fill="#C99A3C"/>
      <rect x="160" y="98" width="40" height="10" rx="2" fill="#C99A3C"/>
      {fan_svg(68, 56, 26)}{fan_svg(212, 56, 26)}
      <text x="140" y="52" text-anchor="middle" fill="{T['text_light']}" font-size="15" font-weight="700" font-family="system-ui,sans-serif">GPU</text>
      <text x="140" y="70" text-anchor="middle" fill="{T['blue_soft']}" font-size="10.5" font-weight="600" font-family="ui-monospace,monospace">SM · HBM</text>'''),

    ("alu", "compute", "ALU (Khối số học & logic)", "ALU (Arithmetic Logic Unit)", 160, 140, f'''
      <path d="M 18 22 L 66 22 L 80 54 L 94 22 L 142 22 L 116 118 L 44 118 Z" fill="{T['bg_dark']}" stroke="{T['emerald']}" stroke-width="2.5" stroke-linejoin="round"/>
      <text x="80" y="88" text-anchor="middle" fill="{T['text_light']}" font-size="20" font-weight="800" font-family="ui-monospace,monospace">ALU</text>
      <text x="80" y="106" text-anchor="middle" fill="{T['emerald_soft']}" font-size="10" font-family="ui-monospace,monospace">+ − × &amp; | ⊕</text>
      <line x1="42" y1="6" x2="42" y2="22" stroke="{T['blue']}" stroke-width="2.5"/>
      <line x1="118" y1="6" x2="118" y2="22" stroke="{T['blue']}" stroke-width="2.5"/>
      <line x1="80" y1="118" x2="80" y2="134" stroke="{T['emerald']}" stroke-width="2.5"/>'''),

    ("control-unit", "compute", "Control Unit (Khối điều khiển)", "Control Unit (CU)", 160, 120, f'''
      <rect x="12" y="14" width="136" height="92" rx="14" fill="{T['bg_dark']}" stroke="{T['amber']}" stroke-width="2.5"/>
      <text x="80" y="44" text-anchor="middle" fill="{T['text_light']}" font-size="14" font-weight="700" font-family="system-ui,sans-serif">CONTROL UNIT</text>
      <rect x="26" y="56" width="32" height="16" rx="4" fill="{T['bg_sub']}"/><text x="42" y="68" text-anchor="middle" fill="{T['amber_soft']}" font-size="9" font-family="ui-monospace,monospace">IF</text>
      <rect x="64" y="56" width="32" height="16" rx="4" fill="{T['bg_sub']}"/><text x="80" y="68" text-anchor="middle" fill="{T['amber_soft']}" font-size="9" font-family="ui-monospace,monospace">ID</text>
      <rect x="102" y="56" width="32" height="16" rx="4" fill="{T['bg_sub']}"/><text x="118" y="68" text-anchor="middle" fill="{T['amber_soft']}" font-size="9" font-family="ui-monospace,monospace">EX</text>
      <text x="80" y="92" text-anchor="middle" fill="{T['text_muted']}" font-size="10" font-family="ui-monospace,monospace">FSM · Decode · Clock</text>'''),

    ("registers", "compute", "Tập thanh ghi (Register File)", "Register File", 160, 120, f'''
      <rect x="14" y="12" width="132" height="96" rx="12" fill="{T['bg_dark']}" stroke="{T['blue']}" stroke-width="2.2"/>
      <rect x="26" y="24" width="108" height="16" rx="4" fill="{T['bg_sub']}" stroke="{T['blue_soft']}" stroke-width="1"/>
      <rect x="26" y="46" width="108" height="16" rx="4" fill="{T['bg_sub']}" stroke="{T['blue_soft']}" stroke-width="1"/>
      <rect x="26" y="68" width="108" height="16" rx="4" fill="{T['bg_sub']}" stroke="{T['emerald']}" stroke-width="1.2"/>
      <text x="34" y="36" fill="{T['text_light']}" font-size="10" font-family="ui-monospace,monospace">R0  0x004F1A</text>
      <text x="34" y="58" fill="{T['text_light']}" font-size="10" font-family="ui-monospace,monospace">R1  0x7FFF08</text>
      <text x="34" y="80" fill="{T['emerald_soft']}" font-size="10" font-family="ui-monospace,monospace">PC  0x001024</text>
      <text x="80" y="100" text-anchor="middle" fill="{T['text_muted']}" font-size="9.5" font-family="ui-monospace,monospace">~1 cycle · SRAM</text>'''),

    ("tensor-core", "compute", "Tensor Core (Ma trận MMA)", "Tensor Core (Matrix Unit)", 160, 140, f'''
      <rect x="14" y="14" width="132" height="112" rx="14" fill="{T['bg_dark']}" stroke="{T['violet']}" stroke-width="2.5"/>
      <g transform="translate(30,28)">
        {"".join(f'<rect x="{c*26}" y="{r*18}" width="20" height="13" rx="3" fill="{T["violet"] if (r+c)%2==0 else T["emerald"]}" opacity="0.85"/>' for r in range(4) for c in range(4))}
      </g>
      <text x="80" y="114" text-anchor="middle" fill="{T['text_light']}" font-size="11.5" font-weight="700" font-family="ui-monospace,monospace">D = A×B + C</text>'''),

    # ==================== 2. MEMORY & STORAGE ====================
    ("ram", "memory", "RAM (Bộ nhớ chính DIMM)", "RAM (DIMM Modules)", 140, 160, f'''
      <rect x="14" y="12" width="112" height="136" rx="14" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="2"/>
      <rect x="26" y="24" width="16" height="112" rx="4" fill="{T['emerald']}"/>
      <rect x="50" y="24" width="16" height="112" rx="4" fill="{T['emerald']}" opacity="0.85"/>
      <rect x="74" y="24" width="16" height="112" rx="4" fill="{T['emerald']}" opacity="0.72"/>
      <rect x="98" y="24" width="16" height="112" rx="4" fill="{T['emerald']}" opacity="0.60"/>'''),

    ("cache", "memory", "Bộ nhớ đệm (L1/L2/L3 Cache)", "Cache Hierarchy (L1/L2/L3)", 160, 130, f'''
      <rect x="12" y="12" width="136" height="106" rx="14" fill="{T['bg_dark']}" stroke="{T['amber']}" stroke-width="2.2"/>
      <rect x="26" y="24" width="108" height="22" rx="5" fill="{T['emerald']}" opacity="0.9"/>
      <rect x="26" y="54" width="108" height="22" rx="5" fill="{T['blue']}" opacity="0.85"/>
      <rect x="26" y="84" width="108" height="22" rx="5" fill="{T['violet']}" opacity="0.8"/>
      <text x="80" y="39" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700" font-family="ui-monospace,monospace">L1 · 64 KB · 4cy</text>
      <text x="80" y="69" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700" font-family="ui-monospace,monospace">L2 · 1 MB · 12cy</text>
      <text x="80" y="99" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700" font-family="ui-monospace,monospace">L3 · 32 MB · 40cy</text>'''),

    ("hbm", "memory", "HBM3 (Bộ nhớ băng thông cao)", "HBM3 Stacked Memory", 140, 140, f'''
      <rect x="18" y="96" width="104" height="26" rx="6" fill="{T['bg_darker']}" stroke="{T['amber']}" stroke-width="2"/>
      <rect x="24" y="74" width="92" height="18" rx="4" fill="{T['bg_dark']}" stroke="{T['emerald']}" stroke-width="1.8"/>
      <rect x="24" y="52" width="92" height="18" rx="4" fill="{T['bg_dark']}" stroke="{T['emerald']}" stroke-width="1.8"/>
      <rect x="24" y="30" width="92" height="18" rx="4" fill="{T['bg_dark']}" stroke="{T['emerald']}" stroke-width="1.8"/>
      <line x1="46" y1="30" x2="46" y2="96" stroke="{T['amber_soft']}" stroke-width="1.6" stroke-dasharray="3 2"/>
      <line x1="70" y1="30" x2="70" y2="96" stroke="{T['amber_soft']}" stroke-width="1.6" stroke-dasharray="3 2"/>
      <line x1="94" y1="30" x2="94" y2="96" stroke="{T['amber_soft']}" stroke-width="1.6" stroke-dasharray="3 2"/>
      <text x="70" y="113" text-anchor="middle" fill="{T['text_light']}" font-size="11" font-weight="700" font-family="ui-monospace,monospace">HBM3 · TSV</text>'''),

    ("ssd", "memory", "Ổ cứng NVMe SSD", "NVMe SSD Drive", 200, 100, f'''
      <rect x="12" y="18" width="176" height="64" rx="10" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="2"/>
      <rect x="12" y="34" width="10" height="32" rx="2" fill="#C99A3C"/>
      <rect x="34" y="28" width="38" height="44" rx="5" fill="{T['bg_sub']}" stroke="{T['emerald']}" stroke-width="1.5"/>
      <rect x="82" y="28" width="38" height="44" rx="5" fill="{T['bg_sub']}" stroke="{T['emerald']}" stroke-width="1.5"/>
      <rect x="130" y="28" width="44" height="44" rx="5" fill="{T['bg_darker']}" stroke="{T['blue']}" stroke-width="1.5"/>
      <text x="53" y="54" text-anchor="middle" fill="{T['emerald_soft']}" font-size="9.5" font-weight="700" font-family="ui-monospace,monospace">NAND</text>
      <text x="101" y="54" text-anchor="middle" fill="{T['emerald_soft']}" font-size="9.5" font-weight="700" font-family="ui-monospace,monospace">NAND</text>
      <text x="152" y="54" text-anchor="middle" fill="{T['blue_soft']}" font-size="9.5" font-weight="700" font-family="ui-monospace,monospace">NVMe</text>'''),

    ("hdd", "memory", "Ổ cứng cơ HDD", "Magnetic Hard Drive (HDD)", 160, 140, f'''
      <rect x="18" y="12" width="124" height="116" rx="14" fill="{T['light_fill']}" stroke="{T['stroke_mid']}" stroke-width="2.2"/>
      <circle cx="80" cy="64" r="38" fill="{T['metal']}" stroke="{T['stroke_mid']}" stroke-width="2"/>
      <circle cx="80" cy="64" r="12" fill="{T['bg_dark']}"/>
      <path d="M 46 112 L 74 74" stroke="{T['bg_dark']}" stroke-width="4.5" stroke-linecap="round"/>
      <circle cx="46" cy="112" r="7" fill="{T['stroke_dark']}"/>'''),

    ("rom-bios", "memory", "Chip BIOS / UEFI ROM", "BIOS / UEFI Firmware", 140, 100, f'''
      {pins_h(32, 12, 6, 14)}{pins_h(32, 82, 6, 14)}
      <rect x="20" y="18" width="100" height="64" rx="8" fill="{T['bg_darker']}" stroke="{T['emerald']}" stroke-width="2"/>
      <circle cx="34" cy="34" r="4" fill="{T['emerald']}"/>
      <text x="72" y="55" text-anchor="middle" fill="{T['text_light']}" font-size="14" font-weight="700" font-family="ui-monospace,monospace">BIOS</text>
      <text x="72" y="71" text-anchor="middle" fill="{T['text_muted']}" font-size="9.5" font-family="ui-monospace,monospace">UEFI · Flash</text>'''),

    # ==================== 3. MOTHERBOARD & SYSTEM ====================
    ("motherboard", "system", "Bo mạch chủ (Mainboard)", "Motherboard PCB", 240, 200, f'''
      <rect x="12" y="12" width="216" height="176" rx="14" fill="{T['pcb']}" stroke="#0A3D2E" stroke-width="2.5"/>
      <path d="M 50 60 H 95 M 145 60 H 168 M 120 100 V 132" stroke="#3FB68A" stroke-width="2.2" opacity="0.85"/>
      <rect x="24" y="28" width="24" height="90" rx="6" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="1.5"/>
      <rect x="78" y="34" width="64" height="64" rx="10" fill="{T['bg_dark']}" stroke="{T['emerald']}" stroke-width="2"/>
      <rect x="168" y="30" width="44" height="72" rx="8" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="1.5"/>
      <rect x="175" y="38" width="7" height="56" rx="2" fill="{T['emerald']}"/>
      <rect x="187" y="38" width="7" height="56" rx="2" fill="{T['emerald']}"/>
      <rect x="199" y="38" width="7" height="56" rx="2" fill="{T['emerald']}"/>
      <rect x="34" y="132" width="174" height="36" rx="8" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="1.5"/>
      <text x="110" y="70" text-anchor="middle" fill="{T['text_light']}" font-size="13" font-weight="700" font-family="system-ui,sans-serif">CPU</text>
      <text x="121" y="154" text-anchor="middle" fill="{T['blue_soft']}" font-size="11.5" font-weight="700" font-family="ui-monospace,monospace">PCIe x16 Slot</text>'''),

    ("chassis", "system", "Thùng máy tính (PC Case)", "PC Tower Chassis", 200, 240, f'''
      <rect x="14" y="12" width="172" height="216" rx="18" fill="{T['light_fill']}" stroke="{T['stroke_light']}" stroke-width="2.5"/>
      <rect x="26" y="28" width="114" height="128" rx="10" fill="{T['pcb']}" stroke="#0A3D2E" stroke-width="2"/>
      <rect x="150" y="32" width="24" height="24" rx="6" fill="#FFFFFF" stroke="{T['emerald']}" stroke-width="2"/>
      <circle cx="162" cy="44" r="5" fill="none" stroke="{T['emerald']}" stroke-width="1.8"/>
      <rect x="26" y="170" width="70" height="42" rx="8" fill="{T['bg_dark']}"/>
      <rect x="104" y="170" width="70" height="42" rx="8" fill="{T['bg_dark']}"/>
      <text x="61" y="195" text-anchor="middle" fill="{T['amber_soft']}" font-size="10.5" font-weight="700" font-family="ui-monospace,monospace">PSU</text>
      <text x="139" y="195" text-anchor="middle" fill="{T['emerald_soft']}" font-size="10.5" font-weight="700" font-family="ui-monospace,monospace">SSD</text>'''),

    ("psu", "system", "Bộ nguồn (PSU)", "Power Supply Unit (PSU)", 200, 110, f'''
      <rect x="12" y="14" width="176" height="82" rx="12" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="2"/>
      {fan_svg(54, 55, 24)}
      <text x="132" y="48" text-anchor="middle" fill="{T['text_light']}" font-size="14" font-weight="700" font-family="system-ui,sans-serif">PSU</text>
      <text x="132" y="68" text-anchor="middle" fill="{T['amber_soft']}" font-size="10.5" font-weight="600" font-family="ui-monospace,monospace">12V · 5V · 3.3V</text>'''),

    ("cooling-fan", "system", "Quạt tản nhiệt (Cooling Fan)", "Cooling Fan Module", 120, 120, f'''
      <rect x="12" y="12" width="96" height="96" rx="16" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="2"/>
      <circle cx="24" cy="24" r="3" fill="{T['stroke_light']}"/><circle cx="96" cy="24" r="3" fill="{T['stroke_light']}"/>
      <circle cx="24" cy="96" r="3" fill="{T['stroke_light']}"/><circle cx="96" cy="96" r="3" fill="{T['stroke_light']}"/>
      {fan_svg(60, 60, 34, stroke="#94A3B8", blade="#64748B")}'''),

    ("io-ports", "system", "Cổng vào/ra (I/O Ports)", "I/O Backplane Ports", 80, 180, f'''
      <rect x="12" y="10" width="56" height="160" rx="10" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="2"/>
      <rect x="24" y="24" width="32" height="16" rx="3" fill="{T['blue']}" opacity="0.85"/>
      <rect x="24" y="48" width="32" height="16" rx="3" fill="{T['bg_sub']}" stroke="{T['stroke_light']}" stroke-width="1.2"/>
      <rect x="24" y="72" width="32" height="16" rx="3" fill="{T['bg_sub']}" stroke="{T['stroke_light']}" stroke-width="1.2"/>
      <rect x="24" y="96" width="32" height="20" rx="3" fill="{T['emerald']}" opacity="0.85"/>
      <circle cx="32" cy="136" r="6" fill="{T['emerald_soft']}"/><circle cx="48" cy="136" r="6" fill="{T['rose']}"/>
      <circle cx="40" cy="154" r="6" fill="{T['blue_soft']}"/>'''),

    ("bus-pcie", "system", "Bus hệ thống / PCIe & NVLink", "System Bus / PCIe / NVLink", 220, 80, f'''
      <rect x="12" y="14" width="196" height="52" rx="10" fill="{T['bg_dark']}" stroke="{T['blue']}" stroke-width="2"/>
      <line x1="28" y1="30" x2="192" y2="30" stroke="{T['emerald']}" stroke-width="2.5" stroke-dasharray="8 4"/>
      <line x1="28" y1="42" x2="192" y2="42" stroke="{T['blue_soft']}" stroke-width="2.5"/>
      <line x1="28" y1="54" x2="192" y2="54" stroke="{T['amber']}" stroke-width="2.5" stroke-dasharray="6 4"/>
      <text x="110" y="25" text-anchor="middle" fill="{T['text_light']}" font-size="9.5" font-weight="700" font-family="ui-monospace,monospace">DATA · ADDR · CTRL BUS</text>'''),

    # ==================== 4. PERIPHERALS & I/O ====================
    ("monitor", "peripheral", "Màn hình (Monitor)", "Monitor Display", 220, 170, f'''
      <rect x="14" y="12" width="192" height="122" rx="14" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="2.2"/>
      <rect x="26" y="24" width="168" height="96" rx="6" fill="{T['pcb']}"/>
      <rect x="40" y="38" width="76" height="44" rx="5" fill="#F1F5F9" opacity="0.92"/>
      <rect x="86" y="54" width="90" height="52" rx="5" fill="#E2E8F0" opacity="0.9"/>
      <rect x="92" y="134" width="36" height="18" fill="{T['stroke_light']}"/>
      <rect x="66" y="150" width="88" height="10" rx="5" fill="{T['stroke_light']}"/>'''),

    ("keyboard", "peripheral", "Bàn phím (Keyboard)", "Keyboard", 220, 90, f'''
      <rect x="10" y="12" width="200" height="66" rx="12" fill="{T['light_fill']}" stroke="{T['stroke_light']}" stroke-width="2.2"/>
      <rect x="24" y="24" width="172" height="10" rx="3" fill="{T['metal_mid']}"/>
      <rect x="24" y="40" width="172" height="10" rx="3" fill="{T['metal_mid']}"/>
      <rect x="46" y="56" width="128" height="10" rx="3" fill="{T['metal_mid']}"/>'''),

    ("mouse", "peripheral", "Chuột máy tính (Mouse)", "Computer Mouse", 90, 120, f'''
      <rect x="18" y="12" width="54" height="96" rx="27" fill="{T['light_fill']}" stroke="{T['stroke_light']}" stroke-width="2.2"/>
      <line x1="45" y1="12" x2="45" y2="52" stroke="{T['stroke_light']}" stroke-width="2"/>
      <line x1="18" y1="52" x2="72" y2="52" stroke="{T['stroke_light']}" stroke-width="1.6"/>
      <rect x="41" y="24" width="8" height="16" rx="4" fill="{T['bg_dark']}"/>'''),

    ("webcam", "peripheral", "Webcam (Camera)", "Webcam", 120, 64, f'''
      <rect x="12" y="12" width="96" height="40" rx="14" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="2"/>
      <circle cx="38" cy="32" r="10" fill="{T['bg_darker']}" stroke="{T['emerald']}" stroke-width="2.2"/>
      <circle cx="38" cy="32" r="4" fill="{T['emerald']}"/>
      <text x="76" y="36" text-anchor="middle" fill="{T['text_light']}" font-size="11.5" font-weight="700" font-family="system-ui,sans-serif">CAM</text>'''),

    ("speaker", "peripheral", "Loa (Speaker)", "Speaker", 96, 160, f'''
      <rect x="14" y="12" width="68" height="136" rx="14" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="2.2"/>
      <circle cx="48" cy="48" r="14" fill="{T['bg_sub']}" stroke="{T['stroke_light']}" stroke-width="2"/>
      <circle cx="48" cy="48" r="5" fill="{T['bg_darker']}"/>
      <circle cx="48" cy="104" r="22" fill="{T['bg_sub']}" stroke="{T['stroke_light']}" stroke-width="2"/>
      <circle cx="48" cy="104" r="8" fill="{T['bg_darker']}"/>'''),

    ("mic", "peripheral", "Microphone (Mic)", "Microphone", 90, 120, f'''
      <rect x="14" y="12" width="62" height="96" rx="14" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="2"/>
      <rect x="33" y="24" width="24" height="38" rx="12" fill="{T['stroke_mid']}"/>
      <path d="M 27 52 A 18 18 0 0 0 63 52" fill="none" stroke="{T['metal_mid']}" stroke-width="2.5"/>
      <line x1="45" y1="70" x2="45" y2="88" stroke="{T['metal_mid']}" stroke-width="2.5"/>
      <line x1="31" y1="88" x2="59" y2="88" stroke="{T['metal_mid']}" stroke-width="3" stroke-linecap="round"/>'''),

    ("printer", "peripheral", "Máy in (Printer)", "Printer", 140, 120, f'''
      <rect x="34" y="12" width="72" height="22" rx="4" fill="#FFFFFF" stroke="{T['stroke_light']}" stroke-width="2"/>
      <rect x="14" y="30" width="112" height="66" rx="14" fill="{T['light_fill']}" stroke="{T['stroke_light']}" stroke-width="2.2"/>
      <rect x="34" y="64" width="72" height="34" rx="4" fill="#FFFFFF" stroke="{T['stroke_light']}" stroke-width="2"/>
      <circle cx="106" cy="46" r="4" fill="{T['emerald']}"/>'''),

    ("gamepad", "peripheral", "Tay cầm chơi game (Gamepad)", "Game Controller", 140, 100, f'''
      <rect x="14" y="16" width="112" height="68" rx="22" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="2.2"/>
      <circle cx="46" cy="50" r="13" fill="{T['bg_sub']}" stroke="{T['stroke_mid']}" stroke-width="1.5"/>
      <circle cx="96" cy="50" r="11" fill="{T['emerald']}"/>'''),

    ("joystick", "peripheral", "Cần điều khiển (Joystick)", "Joystick", 100, 110, f'''
      <rect x="14" y="18" width="72" height="78" rx="14" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="2"/>
      <line x1="50" y1="76" x2="50" y2="34" stroke="{T['metal_mid']}" stroke-width="6" stroke-linecap="round"/>
      <circle cx="50" cy="30" r="12" fill="{T['rose']}"/>'''),

    # ==================== 5. NETWORK, CLOUD & DISTRIBUTED ====================
    ("server-node", "network", "Nút máy chủ (Compute Node)", "Server Compute Node", 200, 100, f'''
      <rect x="12" y="14" width="176" height="72" rx="12" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="2"/>
      <circle cx="30" cy="34" r="5" fill="{T['emerald']}"/><circle cx="46" cy="34" r="5" fill="{T['blue']}"/>
      <rect x="64" y="26" width="108" height="16" rx="4" fill="{T['bg_sub']}"/>
      <rect x="24" y="54" width="66" height="20" rx="5" fill="{T['pcb']}" stroke="{T['emerald']}" stroke-width="1.2"/>
      <rect x="98" y="54" width="74" height="20" rx="5" fill="{T['bg_darker']}" stroke="{T['blue']}" stroke-width="1.2"/>
      <text x="57" y="68" text-anchor="middle" fill="{T['text_light']}" font-size="9.5" font-weight="700" font-family="ui-monospace,monospace">2×CPU</text>
      <text x="135" y="68" text-anchor="middle" fill="{T['blue_soft']}" font-size="9.5" font-weight="700" font-family="ui-monospace,monospace">4×GPU</text>'''),

    ("network-switch", "network", "Bộ chuyển mạch (Switch)", "Network Switch", 220, 80, f'''
      <rect x="12" y="14" width="196" height="52" rx="10" fill="{T['bg_dark']}" stroke="{T['emerald']}" stroke-width="2"/>
      {"".join(f'<rect x="{24 + i*20}" y="28" width="13" height="14" rx="2" fill="{T["emerald"] if i%2==0 else T["blue"]}"/>' for i in range(8))}
      <text x="110" y="58" text-anchor="middle" fill="{T['text_muted']}" font-size="9.5" font-family="ui-monospace,monospace">InfiniBand / 400GbE Switch</text>'''),

    ("cluster-rack", "network", "Tủ máy chủ HPC (Cluster Rack)", "HPC Cluster Rack", 140, 200, f'''
      <rect x="14" y="12" width="112" height="176" rx="12" fill="{T['bg_darker']}" stroke="{T['stroke_light']}" stroke-width="2.2"/>
      {"".join(f'<rect x="24" y="{24 + i*38}" width="92" height="28" rx="6" fill="{T["bg_dark"]}" stroke="{T["emerald"] if i==0 else T["stroke_dark"]}" stroke-width="1.5"/><circle cx="36" cy="{38 + i*38}" r="3.5" fill="{T["emerald"]}"/><rect x="48" y="{33 + i*38}" width="58" height="10" rx="3" fill="{T["bg_sub"]}"/>' for i in range(4))}'''),

    ("cloud-network", "network", "Mạng / Đám mây (Cloud)", "Cloud / Internet", 180, 120, f'''
      <path d="M 48 92 H 136 A 24 24 0 0 0 138 45 A 34 34 0 0 0 74 34 A 28 28 0 0 0 48 92 Z" fill="{T['light_fill']}" stroke="{T['blue']}" stroke-width="2.5" stroke-linejoin="round"/>
      <circle cx="72" cy="64" r="4.5" fill="{T['emerald']}"/><circle cx="110" cy="64" r="4.5" fill="{T['blue']}"/>
      <line x1="76" y1="64" x2="106" y2="64" stroke="{T['stroke_mid']}" stroke-width="2" stroke-dasharray="4 3"/>'''),

    ("database", "network", "Cơ sở dữ liệu (Database)", "Database Cylinder", 140, 150, f'''
      <path d="M 24 38 V 114 A 46 16 0 0 0 116 114 V 38" fill="{T['bg_dark']}" stroke="{T['blue']}" stroke-width="2.4"/>
      <ellipse cx="70" cy="38" rx="46" ry="16" fill="{T['bg_sub']}" stroke="{T['blue']}" stroke-width="2.4"/>
      <path d="M 24 64 A 46 14 0 0 0 116 64" fill="none" stroke="{T['blue_soft']}" stroke-width="1.8" opacity="0.75"/>
      <path d="M 24 90 A 46 14 0 0 0 116 90" fill="none" stroke="{T['blue_soft']}" stroke-width="1.8" opacity="0.75"/>
      <text x="70" y="114" text-anchor="middle" fill="{T['emerald_soft']}" font-size="11" font-weight="700" font-family="ui-monospace,monospace">SQL · KV</text>'''),

    ("api-gateway", "network", "Cổng API / Router (Gateway)", "API Gateway / Router", 160, 120, f'''
      <rect x="14" y="16" width="132" height="88" rx="14" fill="{T['bg_dark']}" stroke="{T['emerald']}" stroke-width="2.4"/>
      <line x1="28" y1="48" x2="62" y2="48" stroke="{T['blue_soft']}" stroke-width="2.5"/>
      <line x1="98" y1="36" x2="132" y2="36" stroke="{T['emerald']}" stroke-width="2.5"/>
      <line x1="98" y1="60" x2="132" y2="60" stroke="{T['amber']}" stroke-width="2.5"/>
      <rect x="62" y="30" width="36" height="36" rx="8" fill="{T['bg_sub']}" stroke="{T['emerald']}" stroke-width="1.6"/>
      <text x="80" y="53" text-anchor="middle" fill="{T['text_light']}" font-size="11" font-weight="700" font-family="ui-monospace,monospace">API</text>
      <text x="80" y="88" text-anchor="middle" fill="{T['text_muted']}" font-size="9.5" font-family="ui-monospace,monospace">HTTP · gRPC · TLS</text>'''),

    ("container-pod", "network", "Container / Microservice Pod", "Container / Pod", 160, 120, f'''
      <rect x="12" y="14" width="136" height="92" rx="14" fill="{T['light_fill']}" stroke="{T['blue']}" stroke-width="2.2" stroke-dasharray="6 4"/>
      <rect x="26" y="30" width="48" height="44" rx="8" fill="{T['bg_dark']}" stroke="{T['blue']}" stroke-width="1.8"/>
      <rect x="86" y="30" width="48" height="44" rx="8" fill="{T['bg_dark']}" stroke="{T['emerald']}" stroke-width="1.8"/>
      <text x="50" y="56" text-anchor="middle" fill="{T['blue_soft']}" font-size="10.5" font-weight="700" font-family="ui-monospace,monospace">APP</text>
      <text x="110" y="56" text-anchor="middle" fill="{T['emerald_soft']}" font-size="10.5" font-weight="700" font-family="ui-monospace,monospace">SVC</text>
      <text x="80" y="94" text-anchor="middle" fill="{T['text_dark']}" font-size="10" font-weight="700" font-family="ui-monospace,monospace">Container Pod</text>'''),

    ("load-balancer", "network", "Cân bằng tải (Load Balancer)", "Load Balancer", 160, 120, f'''
      <rect x="14" y="14" width="132" height="92" rx="14" fill="{T['bg_dark']}" stroke="{T['amber']}" stroke-width="2.2"/>
      <circle cx="42" cy="60" r="10" fill="{T['amber']}"/>
      <circle cx="118" cy="36" r="8" fill="{T['emerald']}"/>
      <circle cx="118" cy="60" r="8" fill="{T['emerald']}"/>
      <circle cx="118" cy="84" r="8" fill="{T['emerald']}"/>
      <line x1="52" y1="60" x2="108" y2="36" stroke="{T['amber_soft']}" stroke-width="2"/>
      <line x1="52" y1="60" x2="108" y2="60" stroke="{T['amber_soft']}" stroke-width="2"/>
      <line x1="52" y1="60" x2="108" y2="84" stroke="{T['amber_soft']}" stroke-width="2"/>'''),

    # ==================== 6. CS, ALGORITHMS, AI & SECURITY ====================
    ("binary-tree", "cs", "Cây nhị phân (Binary Tree / BST)", "Binary Tree / BST", 160, 140, f'''
      <rect x="10" y="10" width="140" height="120" rx="14" fill="{T['white']}" stroke="{T['metal_mid']}" stroke-width="2"/>
      <line x1="80" y1="36" x2="48" y2="72" stroke="{T['stroke_mid']}" stroke-width="2.2"/>
      <line x1="80" y1="36" x2="112" y2="72" stroke="{T['stroke_mid']}" stroke-width="2.2"/>
      <line x1="48" y1="72" x2="32" y2="106" stroke="{T['stroke_mid']}" stroke-width="2"/>
      <line x1="48" y1="72" x2="64" y2="106" stroke="{T['stroke_mid']}" stroke-width="2"/>
      <line x1="112" y1="72" x2="128" y2="106" stroke="{T['stroke_mid']}" stroke-width="2"/>
      <circle cx="80" cy="36" r="13" fill="{T['bg_dark']}" stroke="{T['emerald']}" stroke-width="2"/>
      <circle cx="48" cy="72" r="11" fill="{T['blue']}"/><circle cx="112" cy="72" r="11" fill="{T['blue']}"/>
      <circle cx="32" cy="106" r="9" fill="{T['emerald']}"/><circle cx="64" cy="106" r="9" fill="{T['emerald']}"/><circle cx="128" cy="106" r="9" fill="{T['emerald']}"/>'''),

    ("graph-network", "cs", "Đồ thị (Graph G = (V, E))", "Graph Network G=(V,E)", 160, 140, f'''
      <rect x="10" y="10" width="140" height="120" rx="14" fill="{T['white']}" stroke="{T['metal_mid']}" stroke-width="2"/>
      <line x1="42" y1="42" x2="118" y2="38" stroke="{T['stroke_mid']}" stroke-width="2.2"/>
      <line x1="42" y1="42" x2="78" y2="76" stroke="{T['emerald']}" stroke-width="2.6"/>
      <line x1="118" y1="38" x2="78" y2="76" stroke="{T['stroke_mid']}" stroke-width="2"/>
      <line x1="78" y1="76" x2="46" y2="108" stroke="{T['stroke_mid']}" stroke-width="2"/>
      <line x1="78" y1="76" x2="122" y2="104" stroke="{T['emerald']}" stroke-width="2.6"/>
      <line x1="46" y1="108" x2="122" y2="104" stroke="{T['stroke_mid']}" stroke-width="2"/>
      <circle cx="42" cy="42" r="10" fill="{T['emerald']}"/><circle cx="118" cy="38" r="10" fill="{T['blue']}"/>
      <circle cx="78" cy="76" r="11" fill="{T['bg_dark']}"/><circle cx="46" cy="108" r="9" fill="{T['amber']}"/><circle cx="122" cy="104" r="10" fill="{T['emerald']}"/>'''),

    ("hash-table", "cs", "Bảng băm (Hash Table O(1))", "Hash Table", 160, 130, f'''
      <rect x="12" y="12" width="136" height="106" rx="12" fill="{T['bg_dark']}" stroke="{T['stroke_light']}" stroke-width="2"/>
      <rect x="24" y="24" width="38" height="22" rx="5" fill="{T['amber']}"/><text x="43" y="39" text-anchor="middle" fill="#fff" font-size="10" font-weight="700" font-family="ui-monospace,monospace">h(k)</text>
      <line x1="62" y1="35" x2="80" y2="55" stroke="{T['amber_soft']}" stroke-width="2"/>
      <rect x="82" y="22" width="54" height="18" rx="4" fill="{T['bg_sub']}"/>
      <rect x="82" y="46" width="54" height="18" rx="4" fill="{T['emerald']}"/>
      <rect x="82" y="70" width="54" height="18" rx="4" fill="{T['bg_sub']}"/>
      <rect x="82" y="94" width="54" height="14" rx="4" fill="{T['bg_sub']}"/>
      <text x="109" y="59" text-anchor="middle" fill="#fff" font-size="9.5" font-weight="700" font-family="ui-monospace,monospace">bucket[i]</text>'''),

    ("stack-queue", "cs", "Ngăn xếp & Hàng đợi (Stack/Queue)", "Stack & Queue", 160, 130, f'''
      <rect x="12" y="12" width="136" height="106" rx="12" fill="{T['white']}" stroke="{T['metal_mid']}" stroke-width="2"/>
      <path d="M 28 28 V 104 H 72 V 28" fill="none" stroke="{T['bg_dark']}" stroke-width="2.5"/>
      <rect x="34" y="84" width="32" height="14" rx="3" fill="{T['blue']}"/>
      <rect x="34" y="66" width="32" height="14" rx="3" fill="{T['emerald']}"/>
      <rect x="34" y="48" width="32" height="14" rx="3" fill="{T['amber']}"/>
      <line x1="88" y1="46" x2="136" y2="46" stroke="{T['bg_dark']}" stroke-width="2.2"/>
      <line x1="88" y1="82" x2="136" y2="82" stroke="{T['bg_dark']}" stroke-width="2.2"/>
      <rect x="92" y="52" width="12" height="24" rx="3" fill="{T['blue']}"/>
      <rect x="108" y="52" width="12" height="24" rx="3" fill="{T['emerald']}"/>
      <rect x="124" y="52" width="12" height="24" rx="3" fill="{T['violet']}"/>'''),

    ("linked-list", "cs", "Danh sách liên kết (Linked List)", "Linked List", 200, 90, f'''
      <rect x="10" y="12" width="180" height="66" rx="12" fill="{T['white']}" stroke="{T['metal_mid']}" stroke-width="2"/>
      {"".join(f'<rect x="{22 + i*58}" y="28" width="40" height="34" rx="6" fill="{T["bg_dark"]}" stroke="{T["emerald"]}" stroke-width="1.8"/><line x1="{46 + i*58}" y1="28" x2="{46 + i*58}" y2="62" stroke="{T["stroke_light"]}" stroke-width="1.4"/><circle cx="{54 + i*58}" cy="45" r="3" fill="{T["emerald"]}"/>' for i in range(3))}
      <line x1="62" y1="45" x2="78" y2="45" stroke="{T['emerald']}" stroke-width="2.2"/>
      <line x1="120" y1="45" x2="136" y2="45" stroke="{T['emerald']}" stroke-width="2.2"/>'''),

    ("neural-net", "cs", "Mạng Nơ-ron (Neural Network)", "Neural Network (MLP)", 180, 140, f'''
      <rect x="10" y="10" width="160" height="120" rx="14" fill="{T['bg_dark']}" stroke="{T['violet']}" stroke-width="2.2"/>
      {"".join(f'<line x1="42" y1="{y1}" x2="90" y2="{y2}" stroke="{T["violet_soft"]}" stroke-width="1.3" opacity="0.55"/>' for y1 in (38,70,102) for y2 in (30,57,83,110))}
      {"".join(f'<line x1="90" y1="{y2}" x2="138" y2="{y3}" stroke="{T["emerald_soft"]}" stroke-width="1.3" opacity="0.6"/>' for y2 in (30,57,83,110) for y3 in (52,88))}
      {"".join(f'<circle cx="42" cy="{y}" r="7.5" fill="{T["blue"]}"/>' for y in (38,70,102))}
      {"".join(f'<circle cx="90" cy="{y}" r="7" fill="{T["violet"]}"/>' for y in (30,57,83,110))}
      {"".join(f'<circle cx="138" cy="{y}" r="8" fill="{T["emerald"]}"/>' for y in (52,88))}'''),

    ("lock-crypto", "cs", "Mã hóa & Bảo mật (Cipher / AES)", "Encryption / Cipher Lock", 130, 140, f'''
      <path d="M 42 58 V 40 A 23 23 0 0 1 88 40 V 58" fill="none" stroke="{T['emerald']}" stroke-width="6" stroke-linecap="round"/>
      <rect x="24" y="56" width="82" height="68" rx="14" fill="{T['bg_dark']}" stroke="{T['emerald']}" stroke-width="2.4"/>
      <circle cx="65" cy="84" r="8" fill="{T['emerald']}"/>
      <rect x="62" y="88" width="6" height="18" rx="3" fill="{T['emerald']}"/>'''),

    ("key-pair", "cs", "Khóa công khai / Bí mật (RSA / ECC)", "Public-Private Key Pair", 160, 110, f'''
      <rect x="10" y="12" width="140" height="86" rx="14" fill="{T['bg_dark']}" stroke="{T['amber']}" stroke-width="2.2"/>
      <circle cx="46" cy="55" r="16" fill="none" stroke="{T['amber']}" stroke-width="4.5"/>
      <line x1="62" y1="55" x2="128" y2="55" stroke="{T['amber']}" stroke-width="4.5" stroke-linecap="round"/>
      <line x1="104" y1="55" x2="104" y2="70" stroke="{T['amber']}" stroke-width="4.5" stroke-linecap="round"/>
      <line x1="120" y1="55" x2="120" y2="68" stroke="{T['amber']}" stroke-width="4.5" stroke-linecap="round"/>'''),

    # ==================== 7. CALCULUS & ANALYSIS ====================
    ("limit-eps-delta", "calculus", "Giới hạn ε–δ (Limit Band)", "ε–δ Limit Band", 160, 140, f'''
      <rect x="10" y="10" width="140" height="120" rx="14" fill="{T['white']}" stroke="{T['metal_mid']}" stroke-width="2"/>
      <rect x="22" y="48" width="116" height="36" fill="rgba(16,185,129,0.18)" stroke="{T['emerald']}" stroke-width="1.2" stroke-dasharray="4 3"/>
      <rect x="64" y="20" width="34" height="98" fill="rgba(37,99,235,0.14)" stroke="{T['blue']}" stroke-width="1.2" stroke-dasharray="4 3"/>
      <path d="M 24 106 Q 80 70 134 26" fill="none" stroke="{T['bg_dark']}" stroke-width="3"/>
      <circle cx="81" cy="66" r="5" fill="#fff" stroke="{T['rose']}" stroke-width="2.5"/>
      <text x="128" y="44" text-anchor="end" fill="{T['pcb']}" font-size="11" font-weight="700" font-family="ui-monospace,monospace">±ε</text>
      <text x="81" y="114" text-anchor="middle" fill="{T['blue']}" font-size="11" font-weight="700" font-family="ui-monospace,monospace">±δ</text>'''),

    ("derivative-tangent", "calculus", "Đạo hàm & Tiếp tuyến f'(x₀)", "Derivative & Tangent Line", 160, 140, f'''
      <rect x="10" y="10" width="140" height="120" rx="14" fill="{T['white']}" stroke="{T['metal_mid']}" stroke-width="2"/>
      <line x1="22" y1="114" x2="140" y2="114" stroke="{T['stroke_light']}" stroke-width="1.5"/>
      <line x1="26" y1="118" x2="26" y2="20" stroke="{T['stroke_light']}" stroke-width="1.5"/>
      <path d="M 30 104 Q 82 100 134 28" fill="none" stroke="{T['bg_dark']}" stroke-width="3"/>
      <line x1="44" y1="108" x2="128" y2="42" stroke="{T['emerald']}" stroke-width="2.5"/>
      <circle cx="86" cy="75" r="5.5" fill="{T['rose']}"/>
      <text x="58" y="42" fill="{T['pcb']}" font-size="12" font-weight="700" font-family="ui-monospace,monospace">f'(x₀)</text>'''),

    ("integral-riemann", "calculus", "Tích phân Riemann ∫ f(x)dx", "Riemann Integral", 160, 140, f'''
      <rect x="10" y="10" width="140" height="120" rx="14" fill="{T['white']}" stroke="{T['metal_mid']}" stroke-width="2"/>
      <rect x="30" y="88" width="20" height="24" fill="rgba(217,119,6,0.28)" stroke="{T['amber']}" stroke-width="1.4"/>
      <rect x="50" y="76" width="20" height="36" fill="rgba(217,119,6,0.28)" stroke="{T['amber']}" stroke-width="1.4"/>
      <rect x="70" y="60" width="20" height="52" fill="rgba(217,119,6,0.28)" stroke="{T['amber']}" stroke-width="1.4"/>
      <rect x="90" y="44" width="20" height="68" fill="rgba(217,119,6,0.28)" stroke="{T['amber']}" stroke-width="1.4"/>
      <rect x="110" y="32" width="20" height="80" fill="rgba(16,185,129,0.4)" stroke="{T['emerald']}" stroke-width="1.6"/>
      <path d="M 24 94 Q 80 76 134 26" fill="none" stroke="{T['bg_dark']}" stroke-width="2.8"/>
      <text x="34" y="42" fill="{T['amber']}" font-size="13" font-weight="800" font-family="ui-monospace,monospace">∫ f dx</text>'''),

    ("taylor-series", "calculus", "Chuỗi Taylor & Fourier ∑", "Taylor & Fourier Series", 160, 140, f'''
      <rect x="10" y="10" width="140" height="120" rx="14" fill="{T['white']}" stroke="{T['metal_mid']}" stroke-width="2"/>
      <line x1="20" y1="70" x2="140" y2="70" stroke="{T['stroke_light']}" stroke-width="1.4"/>
      <path d="M 22 70 C 44 20, 68 20, 80 70 C 92 120, 116 120, 138 70" fill="none" stroke="{T['bg_dark']}" stroke-width="3"/>
      <path d="M 32 104 Q 80 70 128 36" fill="none" stroke="{T['rose']}" stroke-width="2" stroke-dasharray="5 3"/>
      <path d="M 26 88 C 52 24, 68 32, 80 70 C 92 108, 108 116, 134 52" fill="none" stroke="{T['violet']}" stroke-width="2.2" stroke-dasharray="4 3"/>
      <text x="134" y="32" text-anchor="end" fill="{T['violet']}" font-size="11.5" font-weight="700" font-family="ui-monospace,monospace">P_n(x)</text>'''),

    ("vector-field", "calculus", "Trường Vector (Div & Curl)", "Vector Field (Div/Curl)", 160, 140, f'''
      <rect x="10" y="10" width="140" height="120" rx="14" fill="{T['white']}" stroke="{T['metal_mid']}" stroke-width="2"/>
      <circle cx="80" cy="70" r="42" fill="rgba(16,185,129,0.1)" stroke="{T['emerald']}" stroke-width="2" stroke-dasharray="5 4"/>
      <path d="M 52 46 L 74 36 M 106 46 L 114 68 M 106 94 L 84 104 M 52 94 L 44 72" stroke="{T['blue']}" stroke-width="2.8" stroke-linecap="round"/>
      <circle cx="80" cy="70" r="10" fill="rgba(225,29,72,0.18)" stroke="{T['rose']}" stroke-width="2"/>
      <text x="80" y="74" text-anchor="middle" fill="{T['rose']}" font-size="9.5" font-weight="800" font-family="ui-monospace,monospace">∇×</text>'''),

    ("stokes-boundary", "calculus", "Định lý Stokes ∫∂Ω ω = ∫Ω dω", "Stokes Boundary Theorem", 160, 140, f'''
      <rect x="10" y="10" width="140" height="120" rx="14" fill="{T['bg_dark']}" stroke="{T['emerald']}" stroke-width="2.2"/>
      <rect x="30" y="26" width="100" height="72" rx="6" fill="rgba(16,185,129,0.14)" stroke="{T['emerald']}" stroke-width="3"/>
      <line x1="80" y1="26" x2="80" y2="98" stroke="{T['rose']}" stroke-width="2" stroke-dasharray="4 3"/>
      <line x1="30" y1="62" x2="130" y2="62" stroke="{T['rose']}" stroke-width="2" stroke-dasharray="4 3"/>
      <text x="80" y="118" text-anchor="middle" fill="{T['emerald_soft']}" font-size="11.5" font-weight="700" font-family="ui-monospace,monospace">∫∂Ω ω = ∫Ω dω</text>'''),

    # ==================== 8. LINEAR ALGEBRA, PROBABILITY & MATH ====================
    ("matrix-grid", "math", "Ma trận & Biến đổi tuyến tính", "Matrix A (m × n)", 160, 140, f'''
      <rect x="10" y="10" width="140" height="120" rx="14" fill="{T['bg_dark']}" stroke="{T['blue']}" stroke-width="2.2"/>
      <path d="M 38 28 H 28 V 112 H 38 M 122 28 H 132 V 112 H 122" fill="none" stroke="{T['blue_soft']}" stroke-width="3"/>
      {"".join(f'<rect x="{44 + c*26}" y="{34 + r*24}" width="20" height="18" rx="4" fill="{T["emerald"] if r==c else T["bg_sub"]}"/>' for r in range(3) for c in range(3))}'''),

    ("vector-space", "math", "Không gian Vector & Cơ sở", "Vector Space & Basis", 160, 140, f'''
      <rect x="10" y="10" width="140" height="120" rx="14" fill="{T['white']}" stroke="{T['metal_mid']}" stroke-width="2"/>
      <line x1="28" y1="108" x2="134" y2="108" stroke="{T['stroke_light']}" stroke-width="1.5"/>
      <line x1="38" y1="118" x2="38" y2="22" stroke="{T['stroke_light']}" stroke-width="1.5"/>
      <line x1="38" y1="108" x2="112" y2="82" stroke="{T['blue']}" stroke-width="3.2" stroke-linecap="round"/>
      <line x1="38" y1="108" x2="66" y2="38" stroke="{T['emerald']}" stroke-width="3.2" stroke-linecap="round"/>
      <line x1="38" y1="108" x2="132" y2="26" stroke="{T['rose']}" stroke-width="2.6" stroke-dasharray="5 3"/>
      <text x="116" y="88" fill="{T['blue']}" font-size="11" font-weight="700" font-family="ui-monospace,monospace">v₁</text>
      <text x="52" y="34" fill="{T['pcb']}" font-size="11" font-weight="700" font-family="ui-monospace,monospace">v₂</text>'''),

    ("eigen-transform", "math", "Trị riêng & Vector riêng Av = λv", "Eigenvector Av = λv", 160, 140, f'''
      <rect x="10" y="10" width="140" height="120" rx="14" fill="{T['white']}" stroke="{T['metal_mid']}" stroke-width="2"/>
      <ellipse cx="80" cy="70" rx="48" ry="26" transform="rotate(-24 80 70)" fill="rgba(124,58,237,0.12)" stroke="{T['violet']}" stroke-width="2.2"/>
      <line x1="80" y1="70" x2="122" y2="51" stroke="{T['rose']}" stroke-width="3.2" stroke-linecap="round"/>
      <line x1="80" y1="70" x2="69" y2="46" stroke="{T['emerald']}" stroke-width="2.8" stroke-linecap="round"/>
      <text x="80" y="118" text-anchor="middle" fill="{T['violet']}" font-size="11.5" font-weight="700" font-family="ui-monospace,monospace">A v = λ v</text>'''),

    ("bell-curve", "math", "Phân phối Chuẩn Gauss N(μ, σ²)", "Gaussian Distribution", 160, 140, f'''
      <rect x="10" y="10" width="140" height="120" rx="14" fill="{T['white']}" stroke="{T['metal_mid']}" stroke-width="2"/>
      <path d="M 22 106 C 46 106, 56 32, 80 32 C 104 32, 114 106, 138 106 Z" fill="rgba(37,99,235,0.2)" stroke="{T['blue']}" stroke-width="2.8"/>
      <line x1="80" y1="32" x2="80" y2="108" stroke="{T['rose']}" stroke-width="2" stroke-dasharray="4 3"/>
      <text x="80" y="122" text-anchor="middle" fill="{T['text_dark']}" font-size="11" font-weight="700" font-family="ui-monospace,monospace">N(μ, σ²)</text>'''),

    ("venn-sets", "math", "Tập hợp & Logic (Venn / Sets)", "Set Theory (Venn)", 160, 140, f'''
      <rect x="10" y="10" width="140" height="120" rx="14" fill="{T['white']}" stroke="{T['metal_mid']}" stroke-width="2"/>
      <circle cx="62" cy="70" r="34" fill="rgba(37,99,235,0.22)" stroke="{T['blue']}" stroke-width="2.4"/>
      <circle cx="98" cy="70" r="34" fill="rgba(16,185,129,0.22)" stroke="{T['emerald']}" stroke-width="2.4"/>
      <text x="48" y="74" text-anchor="middle" fill="{T['blue']}" font-size="13" font-weight="700">A</text>
      <text x="112" y="74" text-anchor="middle" fill="{T['pcb']}" font-size="13" font-weight="700">B</text>
      <text x="80" y="74" text-anchor="middle" fill="{T['text_dark']}" font-size="11" font-weight="800">A∩B</text>'''),

    ("manifold-torus", "math", "Tô-pô & Đa tạp (Torus / Manifold)", "Topology & Manifold", 160, 140, f'''
      <rect x="10" y="10" width="140" height="120" rx="14" fill="{T['bg_dark']}" stroke="{T['violet']}" stroke-width="2.2"/>
      <ellipse cx="80" cy="68" rx="48" ry="30" fill="rgba(139,92,246,0.22)" stroke="{T['violet_soft']}" stroke-width="2.6"/>
      <ellipse cx="80" cy="68" rx="18" ry="9" fill="{T['bg_dark']}" stroke="{T['emerald']}" stroke-width="2.2"/>
      <path d="M 48 56 Q 80 42 112 56" fill="none" stroke="{T['emerald_soft']}" stroke-width="2" stroke-dasharray="4 3"/>
      <text x="80" y="118" text-anchor="middle" fill="{T['violet_soft']}" font-size="10.5" font-weight="700" font-family="ui-monospace,monospace">χ(T²) = 0</text>'''),

    ("optimization-valley", "math", "Tối ưu hóa & Hạ Gradient (Convex)", "Convex Optimization", 160, 140, f'''
      <rect x="10" y="10" width="140" height="120" rx="14" fill="{T['white']}" stroke="{T['metal_mid']}" stroke-width="2"/>
      <ellipse cx="80" cy="70" rx="50" ry="32" fill="none" stroke="{T['metal_mid']}" stroke-width="1.6"/>
      <ellipse cx="80" cy="70" rx="32" ry="20" fill="none" stroke="{T['stroke_light']}" stroke-width="1.6"/>
      <ellipse cx="80" cy="70" rx="14" ry="9" fill="rgba(16,185,129,0.22)" stroke="{T['emerald']}" stroke-width="1.8"/>
      <path d="M 122 44 L 100 56 L 86 66 L 80 70" fill="none" stroke="{T['rose']}" stroke-width="2.6"/>
      <circle cx="122" cy="44" r="4.5" fill="{T['rose']}"/><circle cx="80" cy="70" r="5" fill="{T['emerald']}"/>'''),
]


def build():
    SVG_DIR.mkdir(parents=True, exist_ok=True)
    # Remove any stale SVGs not in current list
    valid_names = {f"{b[0]}.svg" for b in BLOCKS}
    for old in SVG_DIR.glob("*.svg"):
        if old.name not in valid_names:
            old.unlink()

    symbols = []
    catalog = []

    for bid, cat, vi, en, w, h, inner in BLOCKS:
        svg_str = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}" role="img" aria-label="{html.escape(en, quote=True)}">\n'
            f'{inner.strip()}\n'
            f'</svg>\n'
        )
        ET.fromstring(svg_str)
        (SVG_DIR / f"{bid}.svg").write_text(svg_str, encoding="utf-8")

        symbols.append(
            f'  <symbol id="blk-{bid}" viewBox="0 0 {w} {h}">\n'
            f'{inner.strip()}\n'
            f'  </symbol>'
        )
        catalog.append({
            "id": bid,
            "category": cat,
            "vi": vi,
            "en": en,
            "w": w,
            "h": h,
            "file": f"svg/{bid}.svg",
        })

    # 1. Unified sprite sheet
    sprites_str = (
        '<svg xmlns="http://www.w3.org/2000/svg" style="display:none">\n'
        + "\n".join(symbols)
        + "\n</svg>\n"
    )
    ET.fromstring(sprites_str)
    (OUT / "sprites.svg").write_text(sprites_str, encoding="utf-8")

    # 2. Browser helper blocks.js (also exports HWBlocks alias)
    js_str = f"""/* Shared IT & Mathematics SVG Block Library (window.CourseBlocks / window.HWBlocks)
 * Drop any standardized flat-vector SVG block into an <svg> stage or /explore/ scene.
 * Auto-generated by scripts/build_blocks.py ({len(catalog)} blocks across 8 domains).
 */
window.CourseBlocks = window.HWBlocks = (function () {{
  const NS = "http://www.w3.org/2000/svg";
  const CATALOG = {json.dumps(catalog, ensure_ascii=False, indent=2)};
  const BY_ID = Object.create(null);
  CATALOG.forEach(function (item) {{ BY_ID[item.id] = item; }});

  function el(tag, attrs, text) {{
    const n = document.createElementNS(NS, tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {{ n.setAttribute(k, attrs[k]); }});
    if (text != null) n.textContent = text;
    return n;
  }}

  /**
   * Place a shared SVG block inside `parent` (<svg> or <g>).
   * opts: {{ baseUrl, label, sub, zoomable, labelColor, onClick }}
   */
  function place(parent, id, x, y, w, h, opts) {{
    const o = opts || {{}};
    const base = (o.baseUrl || "../public/blocks/").replace(/\\/+$/, "") + "/";
    const meta = BY_ID[id];
    const bw = w || (meta ? meta.w : 140);
    const bh = h || (meta ? meta.h : 120);

    const g = el("g", o.onClick ? {{ class: "clickable", tabindex: "0", role: "button", "aria-label": o.label || (meta ? meta.en : id) }} : {{}});
    g.appendChild(el("image", {{ href: base + "svg/" + id + ".svg", x: x, y: y, width: bw, height: bh, preserveAspectRatio: "xMidYMid meet" }}));

    if (o.label) {{
      const txt = o.label + (o.zoomable ? " ↗" : "");
      g.appendChild(el("text", {{
        x: x + bw / 2, y: y + bh + 18, "text-anchor": "middle",
        fill: o.labelColor || "#0F172A", "font-size": "13.5", "font-weight": "700"
      }}, txt));
    }}
    if (o.sub) {{
      g.appendChild(el("text", {{
        x: x + bw / 2, y: y + bh + 34, "text-anchor": "middle",
        fill: "#64748B", "font-size": "11.5", "font-family": "ui-monospace, monospace"
      }}, o.sub));
    }}
    if (o.onClick) {{
      g.onclick = o.onClick;
      g.onkeydown = function (e) {{ if (e.key === "Enter" || e.key === " ") {{ e.preventDefault(); o.onClick(); }} }};
    }}
    parent.appendChild(g);
    return g;
  }}

  return {{ CATALOG: CATALOG, BY_ID: BY_ID, place: place }};
}})();
"""
    (OUT / "blocks.js").write_text(js_str, encoding="utf-8")
    # Remove old hw-blocks.js if present
    old_js = OUT / "hw-blocks.js"
    if old_js.exists():
        old_js.unlink()

    # 3. Interactive catalog viewer public/blocks/index.html
    html_str = """<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Thư viện Block SVG Dùng chung (IT &amp; Toán) — Course Template</title>
  <link rel="icon" type="image/svg+xml" href="../favicon.svg">
  <style>
    :root { --bg:#f8fafc; --card:#ffffff; --ink:#0f172a; --muted:#475569; --border:#cbd5e1; --accent:#10b981; }
    [data-theme="dark"] { --bg:#0f172a; --card:#1e293b; --ink:#f8fafc; --muted:#94a3b8; --border:#334155; }
    * { box-sizing:border-box; }
    body { margin:0; font-family:system-ui,-apple-system,sans-serif; background:var(--bg); color:var(--ink); }
    header { position:sticky; top:0; z-index:10; display:flex; flex-wrap:wrap; gap:10px; align-items:center; justify-content:space-between; padding:12px 20px; background:var(--card); border-bottom:1px solid var(--border); }
    .controls { display:flex; flex-wrap:wrap; gap:6px; align-items:center; }
    input[type="search"] { padding:7px 12px; border:1px solid var(--border); border-radius:8px; background:var(--bg); color:var(--ink); min-width:240px; }
    button { padding:6px 11px; border:1px solid var(--border); border-radius:8px; background:var(--card); color:var(--ink); cursor:pointer; font-weight:600; font-size:12.5px; }
    button.active { background:var(--accent); color:#fff; border-color:var(--accent); }
    main { max-width:1280px; margin:20px auto; padding:0 20px 48px; }
    .grid { display:grid; grid-template-columns:repeat(auto-fill, minmax(220px, 1fr)); gap:16px; margin-top:16px; }
    .card { background:var(--card); border:1px solid var(--border); border-radius:14px; padding:14px; display:flex; flex-direction:column; gap:10px; }
    .preview { height:130px; display:flex; align-items:center; justify-content:center; background-image:radial-gradient(var(--border) 1px, transparent 1px); background-size:14px 14px; border-radius:10px; padding:10px; }
    .preview img { max-width:100%; max-height:110px; object-fit:contain; }
    .meta { font-size:13px; font-weight:700; }
    .id { font-family:ui-monospace,monospace; font-size:11.5px; color:var(--muted); }
    .copy-row { display:flex; gap:6px; margin-top:auto; }
    .copy-row button { flex:1; font-size:11.5px; padding:5px 6px; }
    .toast { position:fixed; bottom:18px; right:18px; background:#0f172a; color:#fff; padding:9px 14px; border-radius:8px; font-size:13px; opacity:0; transition:opacity .2s; pointer-events:none; }
    .toast.show { opacity:1; }
  </style>
</head>
<body>
  <header>
    <div>
      <strong>Thư viện Block SVG (IT &amp; Toán)</strong>
      <span id="count" style="margin-left:8px;color:var(--muted);font-size:13px;"></span>
    </div>
    <div class="controls">
      <input id="q" type="search" placeholder="Tìm block (cpu, gpu, alu, database, tree, neural, integral, matrix...)">
      <div id="cats" class="controls"></div>
      <button id="btn-theme" type="button">☾ Tối</button>
    </div>
  </header>
  <main>
    <div id="grid" class="grid"></div>
  </main>
  <div id="toast" class="toast">Đã sao chép!</div>
  <script src="blocks.js"></script>
  <script>
    const CATS = [
      ["all", "Tất cả"],
      ["compute", "CPU/GPU/ALU"],
      ["memory", "Bộ nhớ"],
      ["system", "Hệ thống"],
      ["peripheral", "Ngoại vi"],
      ["network", "Mạng & Cloud"],
      ["cs", "CS, AI & Bảo mật"],
      ["calculus", "Giải tích"],
      ["math", "Đại số & Toán"]
    ];
    let activeCat = "all";
    const grid = document.getElementById("grid");
    const qEl = document.getElementById("q");
    const catsEl = document.getElementById("cats");
    const toast = document.getElementById("toast");

    function notify(msg) {
      toast.textContent = msg; toast.classList.add("show");
      setTimeout(() => toast.classList.remove("show"), 1600);
    }

    function renderCats() {
      catsEl.innerHTML = "";
      CATS.forEach(([id, label]) => {
        const b = document.createElement("button");
        b.type = "button"; b.textContent = label;
        if (id === activeCat) b.className = "active";
        b.onclick = () => { activeCat = id; renderCats(); render(); };
        catsEl.appendChild(b);
      });
    }

    function render() {
      const q = qEl.value.trim().toLowerCase();
      const items = window.CourseBlocks.CATALOG.filter(it =>
        (activeCat === "all" || it.category === activeCat) &&
        (!q || it.id.includes(q) || it.vi.toLowerCase().includes(q) || it.en.toLowerCase().includes(q))
      );
      document.getElementById("count").textContent = items.length + " / " + window.CourseBlocks.CATALOG.length + " blocks";
      grid.innerHTML = "";
      items.forEach(it => {
        const card = document.createElement("div"); card.className = "card";
        card.innerHTML = `
          <div class="preview"><img src="${it.file}" alt="${it.en}" loading="lazy"></div>
          <div class="meta">${it.vi}</div>
          <div class="id">${it.id} · ${it.w}×${it.h}</div>
          <div class="copy-row">
            <button type="button" data-mode="img">&lt;img&gt;</button>
            <button type="button" data-mode="use">&lt;use&gt;</button>
            <button type="button" data-mode="js">JS</button>
          </div>`;
        card.querySelectorAll("button").forEach(btn => {
          btn.onclick = () => {
            const m = btn.dataset.mode;
            const code = m === "img"
              ? `<img src="{{ '/public/blocks/svg/${it.id}.svg' | relative_url }}" alt="${it.en}" width="${it.w}">`
              : m === "use"
              ? `<use href="../public/blocks/sprites.svg#blk-${it.id}" x="0" y="0" width="${it.w}" height="${it.h}" />`
              : `CourseBlocks.place(svg, "${it.id}", 40, 40, ${it.w}, ${it.h}, { label: "${it.vi}", zoomable: true, onClick: () => go("${it.id}") });`;
            navigator.clipboard.writeText(code).then(() => notify("Đã copy snippet " + m.toUpperCase() + " cho " + it.id));
          };
        });
        grid.appendChild(card);
      });
    }

    qEl.oninput = render;
    document.getElementById("btn-theme").onclick = function () {
      const dark = document.documentElement.getAttribute("data-theme") === "dark";
      if (dark) { document.documentElement.removeAttribute("data-theme"); this.textContent = "☾ Tối"; }
      else { document.documentElement.setAttribute("data-theme", "dark"); this.textContent = "☀ Sáng"; }
    };
    renderCats(); render();
  </script>
</body>
</html>
"""
    (OUT / "index.html").write_text(html_str, encoding="utf-8")

    # 4. Usage guide README.md
    by_cat = {}
    for item in catalog:
        by_cat.setdefault(item["category"], []).append(f"`{item['id']}`")
    cat_labels = [
        ("compute", "Phần cứng Tính toán (Compute)"),
        ("memory", "Bộ nhớ & Lưu trữ (Memory)"),
        ("system", "Bo mạch & Hệ thống (System)"),
        ("peripheral", "Ngoại vi (Peripherals I/O)"),
        ("network", "Mạng, Cloud & Phân tán (Network & Cloud)"),
        ("cs", "Khoa học Máy tính, AI & Bảo mật (CS, AI & Security)"),
        ("calculus", "Giải tích & Phân tích (Calculus & Analysis)"),
        ("math", "Đại số, Xác suất, Tô-pô & Tối ưu (Algebra & Math)"),
    ]
    rows = "\n".join(f"| **{label}** | {', '.join(by_cat.get(cid, []))} |" for cid, label in cat_labels)

    readme = f"""# Shared IT & Mathematics SVG Block Library (`public/blocks/`)

Bộ **{len(catalog)} block SVG phẳng sáng** thống nhất phong cách *Inside-the-Computer* dùng chung cho toàn bộ hệ sinh thái khóa học tự học (IT, Kiến trúc Máy tính, Tính toán Song song, Khoa học Máy tính, AI, Bảo mật, Giải tích, Đại số tuyến tính, Xác suất, Tô-pô và Tối ưu hóa).

## Cấu trúc

- `svg/<id>.svg` — {len(catalog)} file SVG độc lập, nhẹ (< 2 KB/file), sắc nét ở mọi độ phóng đại.
- `sprites.svg` — Sprite sheet hợp nhất chứa toàn bộ `<symbol id="blk-<id>">`.
- `blocks.js` — Helper JS `window.CourseBlocks.place(svg, id, x, y, w, h, opts)` (có alias `window.HWBlocks`) để ghép nhanh block vào bất kỳ canvas SVG hay trang `/explore/` nào.
- `index.html` — Trang catalog tương tác cho phép tìm kiếm, lọc theo 8 lĩnh vực và copy nhanh snippet (`<img>`, `<use>`, `JS`).

## Danh mục {len(catalog)} blocks theo 8 lĩnh vực

| Lĩnh vực | Danh sách ID |
|---|---|
{rows}

## Cách dùng nhanh

1. **Trong bài giảng Markdown / Jekyll**:
   ```html
   <img src="{{{{ '/public/blocks/svg/cpu.svg' | relative_url }}}}" alt="CPU" width="140">
   ```
2. **Trong SVG sprite (`<use>`)**:
   ```xml
   <use href="../public/blocks/sprites.svg#blk-integral-riemann" x="120" y="80" width="160" height="140" />
   ```
3. **Trong trang `/explore/` hoặc ứng dụng JS tương tác**:
   ```html
   <script src="../public/blocks/blocks.js"></script>
   <script>
     CourseBlocks.place(svg, "neural-net", 100, 120, 180, 140, {{
       label: "Mạng Nơ-ron", zoomable: true, onClick: () => go("neural-net")
     }});
   </script>
   ```

## Tái sinh hoặc mở rộng thêm block mới

Thêm mục mới vào danh sách `BLOCKS` trong `scripts/build_blocks.py` và chạy:

```bash
python3 scripts/build_blocks.py
```
"""
    (OUT / "README.md").write_text(readme, encoding="utf-8")
    print(f"Generated {len(catalog)} SVG blocks across 8 domains in {OUT}")


if __name__ == "__main__":
    build()
