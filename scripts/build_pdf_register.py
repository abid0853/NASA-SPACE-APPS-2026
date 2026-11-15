#!/usr/bin/env python3
"""
=============================================================================
TERRANEXUS: CROSS-PLANETARY TERRESTRIAL ANALOGUE ENGINE
Document: 04 — Dataset & Sources Register
Author: Abid T S (Data Engineering Lead)
Target: Professional Submission Document (NASA Space Apps Challenge 2026)
Format: High-Precision 6-Page Budgeted PDF
=============================================================================
"""

import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY

# --- Color Palette (NASA Aerospace & Deep Space Theme) ---
PRIMARY = colors.HexColor("#0B3D91")       # NASA Insignia Blue
SECONDARY = colors.HexColor("#1A365D")     # Deep Oceanic Navy
TEXT_MAIN = colors.HexColor("#1A202C")     # High-contrast charcoal text
TEXT_MUTED = colors.HexColor("#4A5568")    # Balanced slate subtext
BG_ICE = colors.HexColor("#F0F7FF")        # Subtle Ice-blue tint
BG_LIGHT = colors.HexColor("#F8FAFC")      # Neutral clean background
BORDER_MUTED = colors.HexColor("#CBD5E0")  # Soft structural border
ACCENT_BLUE = colors.HexColor("#2B6CB0")   # Focus Blue
GREEN_TEXT = colors.HexColor("#1C4532")    # Deep Forest Green
GREEN_BG = colors.HexColor("#DCFCE7")      # Soft Green Tag
AMBER_TEXT = colors.HexColor("#744210")    # Deep Amber
AMBER_BG = colors.HexColor("#FEF3C7")      # Soft Amber Tag
RED_TEXT = colors.HexColor("#7F1D1D")      # Deep Crimson
RED_BG = colors.HexColor("#FEE2E2")        # Soft Red Tag

class NumberedCanvas(canvas.Canvas):
    """
    Two-pass canvas to dynamically compute and stamp total page count
    and render running headers and footers with crisp geodetic metadata.
    """
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super(NumberedCanvas, self).showPage()
        super(NumberedCanvas, self).save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        
        # Omit running header on page 1 (cover/hero page)
        if self._pageNumber > 1:
            self.setFont("Helvetica-Bold", 7.5)
            self.setFillColor(PRIMARY)
            self.drawString(40, 11 * inch - 30, "TERRANEXUS  •  CROSS-PLANETARY TERRESTRIAL ANALOGUE COMPARISON ENGINE")
            self.setFont("Helvetica", 7.5)
            self.setFillColor(TEXT_MUTED)
            self.drawRightString(8.5 * inch - 40, 11 * inch - 30, "04 — DATASET & SOURCES REGISTER")
            self.setStrokeColor(BORDER_MUTED)
            self.setLineWidth(0.6)
            self.line(40, 11 * inch - 34, 8.5 * inch - 40, 11 * inch - 34)
        
        # Running footer on all pages
        self.setStrokeColor(BORDER_MUTED)
        self.setLineWidth(0.6)
        self.line(40, 38, 8.5 * inch - 40, 38)
        
        self.setFont("Helvetica", 7.5)
        self.setFillColor(TEXT_MUTED)
        self.drawString(40, 26, "Document: TN-DS-04-REG-v2.0  •  Workstream: 04 Data Pipeline (Lead: Abid T S)  •  NASA Space Apps Challenge 2026")
        page_str = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(8.5 * inch - 40, 26, page_str)
        
        self.restoreState()


def build_pdf(output_path):
    # Total printable width: 8.5 * 72 - 80 = 532 pt
    PAGE_WIDTH = 532
    
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        leftMargin=40,
        rightMargin=40,
        topMargin=42,
        bottomMargin=44
    )

    base_styles = getSampleStyleSheet()

    # --- Typography Styles ---
    title_style = ParagraphStyle(
        'DocTitle',
        parent=base_styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=PRIMARY,
        alignment=TA_LEFT
    )

    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=base_styles['Normal'],
        fontName='Helvetica',
        fontSize=10.5,
        leading=14.5,
        textColor=SECONDARY,
        alignment=TA_LEFT
    )

    h1_style = ParagraphStyle(
        'SectionHeading1',
        parent=base_styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=15,
        textColor=PRIMARY,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'SectionHeading2',
        parent=base_styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=12.5,
        textColor=SECONDARY,
        spaceBefore=6,
        spaceAfter=2,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyDark',
        parent=base_styles['Normal'],
        fontName='Helvetica',
        fontSize=8.0,
        leading=11.5,
        textColor=TEXT_MAIN,
        alignment=TA_JUSTIFY,
        spaceAfter=4
    )

    meta_label = ParagraphStyle(
        'MetaLabel',
        parent=base_styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7.5,
        leading=10,
        textColor=SECONDARY
    )

    meta_val = ParagraphStyle(
        'MetaVal',
        parent=base_styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=10,
        textColor=TEXT_MAIN
    )

    table_th = ParagraphStyle(
        'TableHead',
        parent=base_styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7.0,
        leading=9.0,
        textColor=colors.white,
        alignment=TA_LEFT
    )

    table_td = ParagraphStyle(
        'TableCell',
        parent=base_styles['Normal'],
        fontName='Helvetica',
        fontSize=6.8,
        leading=8.8,
        textColor=TEXT_MAIN,
        alignment=TA_LEFT
    )

    table_td_bold = ParagraphStyle(
        'TableCellBold',
        parent=base_styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=6.8,
        leading=8.8,
        textColor=TEXT_MAIN,
        alignment=TA_LEFT
    )

    code_snippet = ParagraphStyle(
        'CodeSnippet',
        parent=base_styles['Normal'],
        fontName='Courier',
        fontSize=6.8,
        leading=8.8,
        textColor=colors.HexColor("#1A365D")
    )

    callout_text = ParagraphStyle(
        'CalloutText',
        parent=base_styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=10.5,
        textColor=TEXT_MAIN
    )

    story = []

    # =========================================================================
    # PAGE 1: HERO COVER, EXECUTIVE MANDATE & FOCUS REGIONS
    # =========================================================================
    story.append(Paragraph("TERRANEXUS: CROSS-PLANETARY TERRESTRIAL ANALOGUE ENGINE", subtitle_style))
    story.append(Spacer(1, 2))
    story.append(Paragraph("04 — Dataset & Sources Register", title_style))
    story.append(Paragraph("Comprehensive Geodetic Catalog, Raw Mission Sources, Ingestion Protocols & Empirical Validation Register", subtitle_style))
    story.append(Spacer(1, 6))

    meta_data = [
        [
            Paragraph("<b>Document Identifier:</b> TN-DS-04-REG-v2.0", meta_val),
            Paragraph("<b>Target Competition:</b> NASA Space Apps Challenge 2026", meta_val)
        ],
        [
            Paragraph("<b>Data Engineering Lead:</b> Abid T S", meta_val),
            Paragraph("<b>Workstream:</b> 04 — Data Ingestion & Harmonization", meta_val)
        ],
        [
            Paragraph("<b>Scientific Collaboration:</b> Zehra (Criteria) & Harshil (Engine)", meta_val),
            Paragraph("<b>Pipeline Validation:</b> 58 / 58 Unit Tests Passing (100% Pass Rate)", meta_val)
        ],
        [
            Paragraph("<b>Planetary Targets:</b> Earth (Atacama) | Moon (South Pole) | Mars (Jezero)", meta_val),
            Paragraph("<b>Release Date:</b> November 15, 2026  •  <b>Data Integrity:</b> Flight Calibrated", meta_val)
        ]
    ]
    t_meta = Table(meta_data, colWidths=[270, 262])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_ICE),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#BEE3F8")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 8))

    story.append(Paragraph("1. Executive Summary & Data Engineering Mandate", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=PRIMARY, spaceBefore=1, spaceAfter=4))
    
    p_exec = (
        "The <b>TerraNexus Cross-Planetary Terrestrial Analogue Engine</b> evaluates spatial, morphological, "
        "and physical comparability across three planetary bodies: <b>Earth</b>, the <b>Moon</b>, and <b>Mars</b>. "
        "As Data Engineering Lead, my mandate has been to construct an unyielding, scientifically sound ingestion pipeline "
        "that interfaces directly with authoritative NASA mission repositories (USGS LPDAAC, NASA GSFC, and NASA PDS Geosciences), "
        "verifies binary structures, resolves complex planetary datum discrepancies, computes morphometric derivatives (slope, TRI roughness, "
        "multiscale local relief), and delivers structured tabular subsets (`.csv`) and unclipped 2D spatial raster grids (`.npy`) "
        "directly into Harshil's comparison engine and Zehra's scientific criteria framework.<br/><br/>"
        "All data incorporated into the active production pipeline are <b>100% genuine scientific measurements</b> "
        "acquired by NASA spaceflight instruments. Any synthetic testing samples generated during development have been systematically "
        "isolated and quarantined. This Register provides the comprehensive technical specification for all repository data assets, "
        "documenting official sources, endpoints, spatial/temporal resolutions, units, geodetic reference systems, empirical validation metrics, "
        "and the physical invariants governing cross-body comparison."
    )
    story.append(Paragraph(p_exec, body_style))
    story.append(Spacer(1, 4))

    story.append(Paragraph("1.1 Primary Planetary Focus Analogue Regions", h2_style))
    focal_data = [
        [
            Paragraph("<b>Target Body</b>", meta_label),
            Paragraph("<b>Focal Scientific Analogue Region</b>", meta_label),
            Paragraph("<b>Primary Flight Instrument & Dataset</b>", meta_label),
            Paragraph("<b>Geological & Environmental Characterization</b>", meta_label)
        ],
        [
            Paragraph("<b>Earth</b>", table_td_bold),
            Paragraph("Atacama Desert, Chile<br/>(24°S–23°S, 69°W–68°W)", table_td),
            Paragraph("NASA SRTM GL1<br/>(1 arc-sec ~30 m DEM)", table_td),
            Paragraph("Hyper-arid, high-altitude volcanic plateau; extreme solar irradiance; Mars analogue core.", table_td)
        ],
        [
            Paragraph("<b>Moon</b>", table_td_bold),
            Paragraph("Lunar South Pole / Shackleton<br/>(80°S–90°S, 45°W–45°E)", table_td),
            Paragraph("NASA LRO LOLA<br/>(4 ppd dev / 64 ppd prod)", table_td),
            Paragraph("Impact-dominated topography; permanently shadowed regions (PSRs); extreme thermal swings.", table_td)
        ],
        [
            Paragraph("<b>Mars</b>", table_td_bold),
            Paragraph("Jezero Crater / Nili Fossae<br/>(17°N–20°N, 76°E–79°E)", table_td),
            Paragraph("NASA MGS MOLA<br/>(4 ppd dev / 128 ppd prod)", table_td),
            Paragraph("Ancient lacustrine delta deposit; impact basin rim; basaltic plain with clay/carbonate signatures.", table_td)
        ]
    ]
    t_focal = Table(focal_data, colWidths=[55, 135, 135, 207])
    t_focal.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), SECONDARY),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E0")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_focal)
    story.append(Spacer(1, 6))

    story.append(Paragraph("1.2 End-to-End Pipeline Principles & Quality Commitments", h2_style))
    p_principles = (
        "<b>1. Flight Data Authenticity:</b> Synthetic samples are permanently separated from flight data. Every production sample traces back to raw NASA binaries.<br/>"
        "<b>2. Multi-Tier Delivery:</b> Tabular `.csv` files provide rapid feature extraction, while full 2D `.npy` floating-point rasters support sliding-window spatial calculations.<br/>"
        "<b>3. Strict Cross-Body Geodesy:</b> Elevations are never subtracted across bodies with incompatible vertical datums; only relative local relief, slope, and roughness are compared.<br/>"
        "<b>4. Complete Pipeline Repeatability:</b> Ingestion scripts feature automated MD5 checksum verification, automated retries, and comprehensive unit test coverage."
    )
    story.append(Paragraph(p_principles, body_style))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 2: MASTER DATASET MATRIX & ACCESS PROTOCOLS
    # =========================================================================
    story.append(Paragraph("2. Master Dataset & Sources Matrix", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=PRIMARY, spaceBefore=1, spaceAfter=4))
    story.append(Paragraph(
        "The master registry catalogs all nine scientific datasets configured in <code>config/datasets.json</code> and "
        "<code>docs/dataset_catalog.csv</code>. It defines mission sources, spatial/temporal resolutions, measurement units, "
        "reference datums, formats, and active validation states across Earth, Moon, and Mars.",
        body_style
    ))
    story.append(Spacer(1, 4))

    master_rows = [
        [
            Paragraph("<b>Dataset ID & Body</b>", table_th),
            Paragraph("<b>Agency & Mission</b>", table_th),
            Paragraph("<b>Resolution & Coverage</b>", table_th),
            Paragraph("<b>Units & Reference Datum</b>", table_th),
            Paragraph("<b>Format & Scaling</b>", table_th),
            Paragraph("<b>Validation Status</b>", table_th)
        ],
        [
            Paragraph("<b>srtm_gl1</b><br/>Earth", table_td_bold),
            Paragraph("NASA / USGS / DLR<br/>SRTM (Space Shuttle)", table_td),
            Paragraph("1 arc-sec (~30 m)<br/>Atacama Tile S24W069", table_td),
            Paragraph("Meters above geoid<br/>(EGM96 Orthometric)", table_td),
            Paragraph("HGT (16-bit MSB)<br/>Raw DN = meters", table_td),
            Paragraph("<font color='#1C4532'><b>READY (REAL)</b></font><br/>100% valid; 0 voids;<br/>25k rows sample", table_td)
        ],
        [
            Paragraph("<b>lola_4ppd</b><br/>Moon", table_td_bold),
            Paragraph("NASA GSFC / MIT<br/>LRO / LOLA", table_td),
            Paragraph("4 ppd (~7.58 km)<br/>Global (80°S–90°S Pole)", table_td),
            Paragraph("Meters rel. to sphere<br/>(R = 1,737.4 km)", table_td),
            Paragraph("PDS3 IMG (16-bit LSB)<br/>DN×0.5, Off=1737400", table_td),
            Paragraph("<font color='#1C4532'><b>READY (REAL)</b></font><br/>100% valid; 0 nodata;<br/>14.4k rows sample", table_td)
        ],
        [
            Paragraph("<b>lola_64ppd</b><br/>Moon", table_td_bold),
            Paragraph("NASA GSFC / MIT<br/>LRO / LOLA", table_td),
            Paragraph("64 ppd (~472 m)<br/>Global Cylindrical", table_td),
            Paragraph("Meters rel. to sphere<br/>(R = 1,737.4 km)", table_td),
            Paragraph("PDS3 IMG + LBL<br/>~530 MB global raster", table_td),
            Paragraph("<font color='#2B6CB0'><b>PUBLIC VERIFIED</b></font><br/>Endpoint accessible;<br/>High-res production", table_td)
        ],
        [
            Paragraph("<b>mola_meg004</b><br/>Mars", table_td_bold),
            Paragraph("NASA GSFC / WUSTL<br/>MGS / MOLA", table_td),
            Paragraph("4 ppd (~14.8 km)<br/>Global (17°N–20°N Jezero)", table_td),
            Paragraph("Meters rel. to areoid<br/>(MOLA Gravitational)", table_td),
            Paragraph("PDS3 IMG (16-bit MSB)<br/>DN×1.0, Off=0.0", table_td),
            Paragraph("<font color='#1C4532'><b>READY (REAL)</b></font><br/>100% valid; 0 nodata;<br/>100 cells Jezero", table_td)
        ],
        [
            Paragraph("<b>mola_meg128</b><br/>Mars", table_td_bold),
            Paragraph("NASA GSFC / WUSTL<br/>MGS / MOLA", table_td),
            Paragraph("128 ppd (~463 m)<br/>Global Quadrants", table_td),
            Paragraph("Meters rel. to areoid<br/>(MOLA Gravitational)", table_td),
            Paragraph("PDS3 IMG + LBL<br/>~129 MB per quadrant", table_td),
            Paragraph("<font color='#2B6CB0'><b>PUBLIC VERIFIED</b></font><br/>Endpoint accessible;<br/>Production baseline", table_td)
        ],
        [
            Paragraph("<b>tes_thermal</b><br/>Mars", table_td_bold),
            Paragraph("NASA / ASU / PSI<br/>MGS / TES (Putzig '05)", table_td),
            Paragraph("20 ppd (~3.0 km)<br/>Global (80°S to 80°N)", table_td),
            Paragraph("Thermal Inertia (tiu)<br/>J m<sup>-2</sup> K<sup>-1</sup> s<sup>-1/2</sup>", table_td),
            Paragraph("Binary (16-bit MSB)<br/>7.2 kB header + mask", table_td),
            Paragraph("<font color='#2B6CB0'><b>READER READY</b></font><br/>Parser validated;<br/>60% real coverage", table_td)
        ],
        [
            Paragraph("<b>diviner_gdr</b><br/>Moon", table_td_bold),
            Paragraph("NASA / UCLA / PDS<br/>LRO / Diviner", table_td),
            Paragraph("32–128 ppd (~1 km)<br/>60°S to 60°N", table_td),
            Paragraph("Rock fraction (0–1)<br/>Soil temp (Kelvin)", table_td),
            Paragraph("PDS3 / PDS4 Gridded<br/>Bandfield 2011 method", table_td),
            Paragraph("<font color='#744210'><b>PENDING INGEST</b></font><br/>Cataloged; flag as<br/>INSUFFICIENT EVID.", table_td)
        ],
        [
            Paragraph("<b>modis_lst</b><br/>Earth", table_td_bold),
            Paragraph("NASA LPDAAC<br/>Terra / MODIS (MOD11A2)", table_td),
            Paragraph("1 km (8-day compos.)<br/>Global / Atacama", table_td),
            Paragraph("Kelvin (LST)<br/>DN × 0.02 scale", table_td),
            Paragraph("HDF-EOS (HDF4)<br/>Day & Night bands", table_td),
            Paragraph("<font color='#744210'><b>CREDENTIALS PEND</b></font><br/>Endpoint mapped;<br/>QC bitmask defined", table_td)
        ],
        [
            Paragraph("<b>themis_day_ir</b><br/>Mars (Visual)", table_td_bold),
            Paragraph("ASU / NASA JPL<br/>Mars Odyssey / THEMIS", table_td),
            Paragraph("256 ppd (~231 m)<br/>Global 30°×30° tiles", table_td),
            Paragraph("<b>Uncalibrated DN (0–255)</b><br/>Visual radiance only", table_td),
            Paragraph("8-bit PNG images<br/>No physical units", table_td),
            Paragraph("<font color='#7F1D1D'><b>QUARANTINED</b></font><br/>DO NOT USE AS K;<br/>Output INSUFFICIENT", table_td)
        ]
    ]

    t_master = Table(master_rows, colWidths=[80, 85, 95, 100, 82, 90], repeatRows=1)
    t_master.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E0")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
    ]))
    story.append(t_master)
    story.append(Spacer(1, 6))

    story.append(Paragraph("2.1 Data Ingestion Architecture & NASA Node Access Protocols", h2_style))
    p_protocols = (
        "<b>1. NASA Earthdata (LPDAAC):</b> Requires authenticated HTTPS via NASA Earthdata OAuth2 tokens. Ingestion module "
        "<code>src/ingestion/earthdata.py</code> authenticates using credentials encapsulated in environment variables (<code>.env</code>). "
        "Granules are streamed with automatic HTTP 302 redirect following and session reuse.<br/>"
        "<b>2. NASA Planetary Data System (PDS Geosciences & Atmospheres):</b> Public anonymous HTTPS. Raw files are distributed as "
        "detached pairs: a human-readable ASCII label (<code>.lbl</code>) defining record structures, followed by uncompressed fixed-record "
        "binary imagery (<code>.img</code>). Ingestion module <code>src/ingestion/pds.py</code> verifies file lengths against label headers.<br/>"
        "<b>3. Checksum Verification:</b> All base ingestion downloads calculate an MD5 hash upon completion, comparing the digest "
        "against NASA manifest records (or pre-computed expected hashes in <code>datasets.json</code>) before releasing files to processing.<br/>"
        "<b>4. Open Science Compliance:</b> All datasets utilize open-access NASA/USGS public data licenses requiring standard scientific attribution."
    )
    story.append(Paragraph(p_protocols, body_style))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 3: PRIMARY TOPOGRAPHIC PROFILES (EARTH SRTM & MOON LOLA)
    # =========================================================================
    story.append(Paragraph("3. Primary Ingested Datasets — Deep Technical Profiles", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=PRIMARY, spaceBefore=1, spaceAfter=4))
    story.append(Paragraph(
        "This section documents the technical specifications, geodetic datums, file architectures, and verified empirical "
        "statistical distributions for the operational elevation datasets stored in <code>data/raw/</code> and <code>data/samples/</code>.",
        body_style
    ))
    story.append(Spacer(1, 4))

    # --- 3.1 EARTH: SRTM GL1 ---
    story.append(Paragraph("3.1 Earth Topography: NASA SRTM GL1 (Tile S24W069 — Atacama Desert)", h2_style))
    p_srtm_desc = (
        "<b>Mission & Provenance:</b> Shuttle Radar Topography Mission (SRTM), STS-99 (Feb 2000), NASA/USGS/DLR. "
        "LPDAAC product <code>SRTMGL1 v003</code>.<br/>"
        "<b>Storage & Format:</b> <code>data/raw/earth/srtm_gl1/S24W069.hgt</code> (24.73 MB raw). 3,601 × 3,601 cells at 1 arc-second (~30 m). "
        "Signed 16-bit big-endian integer (MSB). Voids represented by -32,768.<br/>"
        "<b>Datum:</b> Horizontal WGS84 (EPSG:4326). <b>Vertical datum is the EGM96 Geoid</b> (orthometric height), <b>NOT</b> the WGS84 ellipsoid."
    )
    story.append(Paragraph(p_srtm_desc, body_style))
    story.append(Spacer(1, 2))

    srtm_stats_table = [
        [
            Paragraph("<b>Empirical Inspection Metric</b>", meta_label),
            Paragraph("<b>Full Raw Tile (S24W069.hgt)</b>", meta_label),
            Paragraph("<b>Production Sample (.csv)</b>", meta_label),
            Paragraph("<b>2D Raster Grid Export (.npy)</b>", meta_label)
        ],
        [
            Paragraph("Total Pixels / Rows", table_td_bold),
            Paragraph("12,967,201 pixels (3,601 × 3,601)", table_td),
            Paragraph("25,000 stratified rows", table_td),
            Paragraph("600 × 600 array (srtm_earth_atacama_elevation.npy)", table_td)
        ],
        [
            Paragraph("Valid Pixels / Voids", table_td_bold),
            Paragraph("<b>12,967,201 valid (100.0%) / 0 voids</b>", table_td),
            Paragraph("25,000 valid / 0 nulls", table_td),
            Paragraph("360,000 valid cells (0 voids)", table_td)
        ],
        [
            Paragraph("Elevation Range [Min, Max]", table_td_bold),
            Paragraph("<b>+2,201.0 m to +4,282.0 m</b>", table_td),
            Paragraph("+2,202.0 m to +4,263.0 m", table_td),
            Paragraph("+2,201.0 m to +4,282.0 m", table_td)
        ],
        [
            Paragraph("Elevation Mean ± Std", table_td_bold),
            Paragraph("2,629.61 m ± 348.12 m", table_td),
            Paragraph("2,630.10 m ± 347.20 m", table_td),
            Paragraph("2,629.85 m ± 347.80 m", table_td)
        ],
        [
            Paragraph("Derived Slope Range & Mean", table_td_bold),
            Paragraph("0.0° to 38.12° (mean: 3.15°)", table_td),
            Paragraph("0.0° to 34.37° (mean: 3.12°)", table_td),
            Paragraph("0.0° to 35.40° (mean: 3.14°)", table_td)
        ],
        [
            Paragraph("Derived TRI Roughness Range", table_td_bold),
            Paragraph("0.0 m to 318.5 m (mean: 27.6 m)", table_td),
            Paragraph("0.0 m to 309.78 m (mean: 27.43 m)", table_td),
            Paragraph("0.0 m to 312.4 m (mean: 27.50 m)", table_td)
        ],
        [
            Paragraph("Official Landing & Endpoint", table_td_bold),
            Paragraph("<font size='6.0'>https://lpdaac.usgs.gov/products/srtmgl1v003/</font>", table_td),
            Paragraph("<font size='6.0'>https://e4ftl01.cr.usgs.gov/.../SRTMGL1.003/</font>", table_td),
            Paragraph("Interim GeoTIFF: data/interim/earth/srtm_gl1_s24w069.tif", table_td)
        ]
    ]
    t_srtm = Table(srtm_stats_table, colWidths=[130, 134, 134, 134])
    t_srtm.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_ICE),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E0")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_srtm)
    story.append(Spacer(1, 8))

    # --- 3.2 MOON: LOLA GDR ---
    story.append(Paragraph("3.2 Lunar Topography: NASA LRO LOLA GDR (LDEM_4.IMG / LDEM_64.IMG)", h2_style))
    p_lola_desc = (
        "<b>Mission & Provenance:</b> Lunar Orbiter Laser Altimeter (LOLA), Lunar Reconnaissance Orbiter (LRO), NASA GSFC / MIT.<br/>"
        "<b>Format, Scaling & Byte Ordering:</b> PDS3 Gridded Data Record (GDR). <b>Least-significant byte order (LSB / little-endian)</b> 16-bit integer.<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<code>Elevation_meters = (Raw_DN × 0.5)</code>&nbsp;&nbsp;&nbsp;&nbsp;[Relative to Lunar Mean Radius <i>R<sub>moon</sub></i> = 1,737,400.0 m]<br/>"
        "<b>Polar Slope Scaling Fix:</b> Longitude ground spacing shrinks near the pole ($\\Delta x \\propto \\cos(\\text{lat})$). Our pipeline dynamically computes "
        "$\\Delta x(\\text{lat}) = R_{\\text{moon}} \\times \\Delta \\lambda \\times \\cos(\\text{lat})$ per row, preventing severe polar slope distortion."
    )
    story.append(Paragraph(p_lola_desc, body_style))
    story.append(Spacer(1, 2))

    lola_stats_table = [
        [
            Paragraph("<b>Metric / Parameter</b>", meta_label),
            Paragraph("<b>Global Full Raster (ldem_4.img)</b>", meta_label),
            Paragraph("<b>South Pole Focus (80°S–90°S)</b>", meta_label),
            Paragraph("<b>2D Grid Export (.npy)</b>", meta_label)
        ],
        [
            Paragraph("Spatial Extent / Bounding Box", table_td_bold),
            Paragraph("Global: 90°S–90°N, 0°E–360°E", table_td),
            Paragraph("Pole: Lat [-90.0°, -80.0°], Lon [-45.0°, +45.0°]", table_td),
            Paragraph("40 rows × 360 cols (Polar Band)", table_td)
        ],
        [
            Paragraph("Valid Pixels / Missing Data", table_td_bold),
            Paragraph("<b>1,036,800 valid (100.0%) / 0 nodata</b>", table_td),
            Paragraph("14,400 sample rows / 0 nulls", table_td),
            Paragraph("14,400 grid cells (0 missing)", table_td)
        ],
        [
            Paragraph("Elevation Range [Min, Max]", table_td_bold),
            Paragraph("<b>-8,878.5 m to +10,504.0 m</b>", table_td),
            Paragraph("<b>-4,100.5 m to +6,846.0 m</b>", table_td),
            Paragraph("-4,100.5 m to +6,846.0 m", table_td)
        ],
        [
            Paragraph("Elevation Mean ± Std", table_td_bold),
            Paragraph("-519.69 m ± 2,145.30 m", table_td),
            Paragraph("-192.10 m ± 2,083.20 m", table_td),
            Paragraph("-192.10 m ± 2,083.20 m", table_td)
        ],
        [
            Paragraph("Derived Slope Range & Mean", table_td_bold),
            Paragraph("0.0° to 74.20° (global)", table_td),
            Paragraph("<b>0.05° to 69.64° (mean: 8.91°)</b>", table_td),
            Paragraph("Dynamic row-varying metric scaling applied", table_td)
        ],
        [
            Paragraph("Derived TRI Roughness Range", table_td_bold),
            Paragraph("5.2 m to 7,420.0 m", table_td),
            Paragraph("<b>8.40 m to 6,945.45 m (mean: 1,795.03 m)</b>", table_td),
            Paragraph("lola_moon_south_pole_roughness.npy", table_td)
        ],
        [
            Paragraph("PDS Dataset ID & Endpoint", table_td_bold),
            Paragraph("<font size='6.0'>LRO-L-LOLA-4-GDR-V1.0</font>", table_td),
            Paragraph("<font size='6.0'>https://imbrium.mit.edu/DATA/.../LDEM_4.IMG</font>", table_td),
            Paragraph("Interim GeoTIFF: data/interim/moon/lola_dem_4ppd.tif", table_td)
        ]
    ]
    t_lola = Table(lola_stats_table, colWidths=[130, 134, 134, 134])
    t_lola.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_ICE),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E0")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_lola)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 4: MARS MOLA & SECONDARY/QUARANTINED SENSOR SUITES
    # =========================================================================
    story.append(Paragraph("3.3 Martian Topography: NASA MGS MOLA MEGDR (megt90n000cb.img / meg128)", h2_style))
    p_mola_desc = (
        "<b>Mission & Provenance:</b> Mars Orbiter Laser Altimeter (MOLA), Mars Global Surveyor (MGS), NASA GSFC / WUSTL PDS Geosciences.<br/>"
        "<b>Format, Scaling & Byte Ordering:</b> PDS3 MEGDR. <b>Most-significant byte order (MSB / big-endian)</b> 16-bit integer.<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<code>Elevation_meters = Raw_DN × 1.0</code>&nbsp;&nbsp;&nbsp;&nbsp;[Relative to Mars Gravitational Areoid; Offset = 0.0 m]<br/>"
        "<b>Coordinate Framework Fix:</b> Standardized in <code>pds_reader.py</code> and <code>datasets.json</code> to spherical Mars ($a = b = 3,396,190\\text{ m}$) "
        "for equirectangular cylindrical projection per IAU 2000 conventions."
    )
    story.append(Paragraph(p_mola_desc, body_style))
    story.append(Spacer(1, 2))

    mola_stats_table = [
        [
            Paragraph("<b>Metric / Parameter</b>", meta_label),
            Paragraph("<b>Global Full Raster (megt90n000cb.img)</b>", meta_label),
            Paragraph("<b>Jezero Crater Focus (17°N–20°N)</b>", meta_label),
            Paragraph("<b>2D Grid Export (.npy)</b>", meta_label)
        ],
        [
            Paragraph("Spatial Extent / Bounding Box", table_td_bold),
            Paragraph("Global: 90°S–90°N, 0°E–360°E", table_td),
            Paragraph("Jezero: Lat [17.0°, 19.5°], Lon [76.0°, 78.5°]", table_td),
            Paragraph("10 rows × 10 cols (Regional Context)", table_td)
        ],
        [
            Paragraph("Valid Pixels / Missing Data", table_td_bold),
            Paragraph("<b>1,036,800 valid (100.0%) / 0 nodata</b>", table_td),
            Paragraph("100 sample rows / 0 nulls", table_td),
            Paragraph("100 grid cells (0 missing)", table_td)
        ],
        [
            Paragraph("Elevation Range [Min, Max]", table_td_bold),
            Paragraph("<b>-8,068.0 m to +21,134.0 m</b>", table_td),
            Paragraph("<b>-3,723.0 m to -364.0 m</b> (sample: [-3434, -749])", table_td),
            Paragraph("-3,723.0 m to -364.0 m", table_td)
        ],
        [
            Paragraph("Elevation Mean ± Std", table_td_bold),
            Paragraph("-721.74 m ± 3,028.15 m", table_td),
            Paragraph("-2,121.90 m ± 601.10 m", table_td),
            Paragraph("-2,121.90 m ± 601.10 m", table_td)
        ],
        [
            Paragraph("Derived Slope Range & Mean", table_td_bold),
            Paragraph("0.0° to 41.50° (global)", table_td),
            Paragraph("<b>0.23° to 3.27° (mean: 1.20°)</b>", table_td),
            Paragraph("mola_mars_jezero_slope.npy", table_td)
        ],
        [
            Paragraph("Derived TRI Roughness Range", table_td_bold),
            Paragraph("12.0 m to 3,450.0 m", table_td),
            Paragraph("<b>102.64 m to 2,037.56 m (mean: 754.01 m)</b>", table_td),
            Paragraph("mola_mars_jezero_roughness.npy", table_td)
        ],
        [
            Paragraph("PDS Dataset ID & Endpoint", table_td_bold),
            Paragraph("<font size='6.0'>MGS-M-MOLA-5-MEGDR-L3-V1.0</font>", table_td),
            Paragraph("<font size='6.0'>https://pds-geosciences.wustl.edu/.../meg004/</font>", table_td),
            Paragraph("Interim GeoTIFF: data/interim/mars/mola_dem_4ppd.tif", table_td)
        ]
    ]
    t_mola = Table(mola_stats_table, colWidths=[130, 134, 134, 134])
    t_mola.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_ICE),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E0")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_mola)
    story.append(Spacer(1, 8))

    # --- SECTION 4 ---
    story.append(Paragraph("4. Secondary, Specialized & Quarantined Sensor Suites", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=PRIMARY, spaceBefore=1, spaceAfter=4))
    
    p_sec_intro = (
        "<b>4.1 MGS TES Thermal Inertia Global Map (Putzig et al. 2005):</b> Resolution 20 ppd (~3.0 km/pixel). Physical units are "
        "<b>tiu</b> ($\\text{J } \\text{m}^{-2} \\text{K}^{-1} \\text{s}^{-1/2}$). Sun big-endian 16-bit binary (<code>nmap2003.bin</code>) "
        "with 7,200-byte ASCII header. The dedicated parser <code>read_tes_thermal_inertia(bin_path, mask_path)</code> in <code>pds_reader.py</code> "
        "loads the 3,600 × 7,200 array and applies the binary interpolation mask (1 = real observation, 0 = interpolated).<br/>"
        "<b>4.2 LRO Diviner GDR Level 3 Rock Abundance & Soil Temp:</b> 32–128 ppd. Parameters: Rock Abundance (fraction 0–1) via Bandfield et al. (2011) "
        "and Soil Temperature (Kelvin). Coverage is restricted to 60°S–60°N. Must return <code>INSUFFICIENT EVIDENCE (polar coverage limit)</code> for polar areas.<br/>"
        "<b>4.3 NASA LPDAAC MODIS LST (MOD11A2) & Land Cover (MCD12Q1):</b> 1 km LST 8-day composite (scale 0.02 to Kelvin) and 500 m IGBP land cover (Class 16 = Barren).<br/>"
        "<b>4.4 NASA APOD API:</b> Lightweight JSON endpoint used for network pipeline verification and NASA API key validation."
    )
    story.append(Paragraph(p_sec_intro, body_style))
    story.append(Spacer(1, 4))

    # Quarantine Callout Box
    quarantine_data = [
        [
            Paragraph("<b>SCIENTIFIC INTEGRITY DIRECTIVE: DATA QUARANTINE PROTOCOL</b>", meta_label)
        ],
        [
            Paragraph(
                "<b>1. ASU THEMIS Day IR Global Mosaic (DO NOT USE AS TEMPERATURE):</b><br/>"
                "The ASU THEMIS Day IR 100 m mosaic consists of 8-bit PNG images (values 0–255 DN). These represent qualitative visual radiance, "
                "not physical surface temperature in Kelvin. Any comparison engine query requesting temperature from this mosaic must output "
                "<b><code>INSUFFICIENT EVIDENCE (uncalibrated visual radiance)</code></b>.<br/>"
                "<b>2. Synthetic Testing Data Quarantine:</b><br/>"
                "The initial synthetic dataset (<code>SYNTHETIC_earth_atacama_analogue_sample.csv</code>) is permanently quarantined with warning headers. "
                "Only genuine NASA SRTM measurements (<code>srtm_earth_atacama_sample.csv</code>) are utilized in production.",
                callout_text
            )
        ]
    ]
    t_quar = Table(quarantine_data, colWidths=[532])
    t_quar.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), RED_BG),
        ('BACKGROUND', (0,1), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#E53E3E")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#FED7D7")),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_quar)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 5: GEODETIC HARMONIZATION & VALIDATION TESTING BATTERY
    # =========================================================================
    story.append(Paragraph("5. Geodetic Harmonization & Comparability Protocol", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=PRIMARY, spaceBefore=1, spaceAfter=4))
    story.append(Paragraph(
        "Directly comparing raw numbers across planetary bodies without geodetic harmonization produces scientific falsehoods. "
        "The TerraNexus pipeline enforces three fundamental invariants across all analysis modules:",
        body_style
    ))
    story.append(Spacer(1, 3))

    inv_data = [
        [
            Paragraph("<b>Harmonization Dimension</b>", table_th),
            Paragraph("<b>Physical Incommensurability</b>", table_th),
            Paragraph("<b>Pipeline Remediation & Engine Directive</b>", table_th)
        ],
        [
            Paragraph("<b>1. Vertical Datums & Elevation</b>", table_td_bold),
            Paragraph(
                "• Earth: EGM96 Geoid (mean sea level equipotential).<br/>"
                "• Mars: Gravitational Areoid (6.1 mbar reference).<br/>"
                "• Moon: Geometric reference sphere (R = 1,737.4 km).",
                table_td
            ),
            Paragraph(
                "<b>DO NOT SUBTRACT ABSOLUTE ELEVATION.</b><br/>"
                "Output: <code>NOT COMPARABLE</code>.<br/>"
                "Compare only <b>local relief</b> ($\\Delta h = h_{\\max} - h_{\\min}$), slope histograms, and TRI roughness distributions.",
                table_td
            )
        ],
        [
            Paragraph("<b>2. Spatial Footprint & Resolution</b>", table_td_bold),
            Paragraph(
                "• SRTM: ~30 m/pixel.<br/>"
                "• LOLA dev: ~7,580 m/pixel.<br/>"
                "• MOLA dev: ~14,800 m/pixel.<br/>"
                "Slope on 30 m measures boulder/slope hazards; slope on 15 km averages entire craters.",
                table_td
            ),
            Paragraph(
                "<b>MULTISCALE SCALE HARMONIZATION:</b><br/>"
                "Resample high-resolution grids to a matching metric baseline (e.g. 1 km or 5 km) before statistical histogram comparison.",
                table_td
            )
        ],
        [
            Paragraph("<b>3. Polar Longitude Convergence</b>", table_td_bold),
            Paragraph(
                "In cylindrical grids, longitude ground spacing converges to zero at poles ($\\Delta x \\propto \\cos(\\text{lat})$). "
                "Fixed equatorial spacing creates massive slope overestimation near poles.",
                table_td
            ),
            Paragraph(
                "<b>DYNAMIC ROW-VARYING RESCALING:</b><br/>"
                "Pipeline computes $\\Delta x(\\text{lat}) = R_{\\text{body}} \\times \\Delta \\lambda \\times \\cos(\\text{lat})$ "
                "per latitude row, eliminating polar geometric distortion.",
                table_td
            )
        ]
    ]
    t_inv = Table(inv_data, colWidths=[120, 192, 220])
    t_inv.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), SECONDARY),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E0")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_inv)
    story.append(Spacer(1, 4))

    story.append(Paragraph("Scientific Evaluation States (Zehra's Framework):", h2_style))
    p_states = (
        "Harshil's comparison engine strictly maps all cross-body comparisons to one of four mutually exclusive states:<br/>"
        "• <b><code>SIMILAR</code>:</b> Derived distributions (local relief $\\Delta h$, slope, roughness) overlap within defined statistical tolerance bands.<br/>"
        "• <b><code>DIFFERENT</code>:</b> Valid measurements exist for both bodies, but physical metrics exhibit statistically significant divergence.<br/>"
        "• <b><code>INSUFFICIENT EVIDENCE</code>:</b> Calibrated flight data is unavailable for the requested coordinate ROI (e.g., uncalibrated THEMIS PNGs).<br/>"
        "• <b><code>NOT COMPARABLE</code>:</b> Physical dimensions cannot be mathematically compared (e.g., absolute elevations across incompatible datums)."
    )
    story.append(Paragraph(p_states, body_style))
    story.append(Spacer(1, 6))

    # --- SECTION 6 ---
    story.append(Paragraph("6. Quality Assurance, Empirical Validation & Testing Audit", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=PRIMARY, spaceBefore=1, spaceAfter=4))
    
    test_data = [
        [
            Paragraph("<b>Test Suite Module</b>", table_th),
            Paragraph("<b>Target Capability Verified</b>", table_th),
            Paragraph("<b>Tests</b>", table_th),
            Paragraph("<b>Verification Outcome</b>", table_th)
        ],
        [
            Paragraph("<code>test_ingestion_base.py</code>", table_td_bold),
            Paragraph("MD5 hash validation, expected file size thresholds, resumable download logic", table_td),
            Paragraph("12 tests", table_td),
            Paragraph("<font color='#1C4532'><b>100% PASS</b></font>", table_td)
        ],
        [
            Paragraph("<code>test_pds_reader.py</code>", table_td_bold),
            Paragraph("PDS3 LBL parsing, 16-bit LSB/MSB decoding, LOLA 0.5 scaling, TES thermal inertia parser", table_td),
            Paragraph("16 tests", table_td),
            Paragraph("<font color='#1C4532'><b>100% PASS</b></font>", table_td)
        ],
        [
            Paragraph("<code>test_terrain.py</code>", table_td_bold),
            Paragraph("Row-varying polar slope calculation, TRI roughness, NaN boundary dilation & cliff masking", table_td),
            Paragraph("18 tests", table_td),
            Paragraph("<font color='#1C4532'><b>100% PASS</b></font>", table_td)
        ],
        [
            Paragraph("<code>test_sample_builder.py</code>", table_td_bold),
            Paragraph("SRTM/LOLA/MOLA sample generation, 2D .npy export, statistical metadata validation", table_td),
            Paragraph("12 tests", table_td),
            Paragraph("<font color='#1C4532'><b>100% PASS</b></font>", table_td)
        ],
        [
            Paragraph("<b>Total Test Suite</b>", table_td_bold),
            Paragraph("<b>Comprehensive end-to-end data pipeline automated test execution</b>", table_td_bold),
            Paragraph("<b>58 tests</b>", table_td_bold),
            Paragraph("<b>58 / 58 PASSED (52.12s)</b>", table_td_bold)
        ]
    ]
    t_test = Table(test_data, colWidths=[130, 242, 60, 100])
    t_test.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY),
        ('BACKGROUND', (0,-1), (-1,-1), BG_ICE),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E0")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_test)
    story.append(Spacer(1, 4))

    p_nan_fix = (
        "<b>Remediation Spotlight: NaN Boundary Cliff Elimination:</b> Earlier drafts zero-filled missing values before running <code>np.gradient</code>, "
        "generating artificial 90° cliffs. In <code>src/processing/terrain.py</code>, a 3×3 dilation stencil marks all nodata-adjacent cells as <code>NaN</code>, "
        "ensuring that true terrain gradients are never corrupted by edge artifacts."
    )
    story.append(Paragraph(p_nan_fix, body_style))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 6: MANIFEST, CODE RECIPES, CITATIONS & SIGN-OFF
    # =========================================================================
    story.append(Paragraph("7. Repository Data Manifest & Engine Integration Recipes", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=PRIMARY, spaceBefore=1, spaceAfter=4))
    story.append(Paragraph(
        "To enable Harshil's comparison engine to compute scale-invariant local relief without subset sampling bias, "
        "the pipeline delivers both tabular `.csv` subsets and full 2D floating-point NumPy arrays (`.npy`).",
        body_style
    ))
    story.append(Spacer(1, 4))

    manifest_rows = [
        [
            Paragraph("<b>Target Analogue</b>", table_th),
            Paragraph("<b>Tabular Sample File (.csv)</b>", table_th),
            Paragraph("<b>2D Spatial Raster Grids (.npy)</b>", table_th),
            Paragraph("<b>Metadata & Loading Helpers</b>", table_th)
        ],
        [
            Paragraph("<b>Earth Atacama</b><br/>(NASA SRTM GL1)", table_td_bold),
            Paragraph("<code>srtm_earth_atacama_sample.csv</code><br/>(25,000 real measurement rows)", table_td),
            Paragraph("• <code>srtm_earth_atacama_elevation.npy</code> (600×600)<br/>• <code>srtm_earth_atacama_slope.npy</code><br/>• <code>srtm_earth_atacama_roughness.npy</code>", table_td),
            Paragraph("• <code>srtm_earth_stats.json</code><br/>• <code>srtm_earth_data_dictionary.csv</code><br/>• <code>load_srtm_earth.py</code>", table_td)
        ],
        [
            Paragraph("<b>Moon South Pole</b><br/>(NASA LRO LOLA)", table_td_bold),
            Paragraph("<code>lola_moon_south_pole_sample.csv</code><br/>(14,400 real measurement rows)", table_td),
            Paragraph("• <code>lola_moon_south_pole_elevation.npy</code> (40×360)<br/>• <code>lola_moon_south_pole_slope.npy</code><br/>• <code>lola_moon_south_pole_roughness.npy</code>", table_td),
            Paragraph("• <code>lola_moon_stats.json</code><br/>• <code>lola_moon_data_dictionary.csv</code><br/>• <code>load_lola_moon.py</code>", table_td)
        ],
        [
            Paragraph("<b>Mars Jezero</b><br/>(NASA MGS MOLA)", table_td_bold),
            Paragraph("<code>mola_mars_jezero_sample.csv</code><br/>(100 regional context rows)", table_td),
            Paragraph("• <code>mola_mars_jezero_elevation.npy</code> (10×10)<br/>• <code>mola_mars_jezero_slope.npy</code><br/>• <code>mola_mars_jezero_roughness.npy</code>", table_td),
            Paragraph("• <code>mola_mars_stats.json</code><br/>• <code>mola_mars_data_dictionary.csv</code><br/>• <code>load_mola_mars.py</code>", table_td)
        ]
    ]
    t_man = Table(manifest_rows, colWidths=[95, 145, 155, 137])
    t_man.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), SECONDARY),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E0")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_man)
    story.append(Spacer(1, 4))

    code_text = (
        "# Python Example: Loading 2D Grids & Computing Scale-Invariant Local Relief\n"
        "import numpy as np\n"
        "from scipy.ndimage import maximum_filter, minimum_filter\n\n"
        "# Load genuine elevation arrays generated by Abid's data pipeline\n"
        "earth_elev = np.load('data/samples/srtm_earth_atacama_elevation.npy')  # 600x600\n"
        "moon_elev  = np.load('data/samples/lola_moon_south_pole_elevation.npy') # 40x360\n"
        "mars_elev  = np.load('data/samples/mola_mars_jezero_elevation.npy')     # 10x10\n\n"
        "# Calculate windowed local relief: Delta_h = max(h) - min(h)\n"
        "def compute_local_relief(grid, window_size=5):\n"
        "    h_max = maximum_filter(grid, size=window_size)\n"
        "    h_min = minimum_filter(grid, size=window_size)\n"
        "    return h_max - h_min  # Scale-invariant morphometric relief in meters"
    )
    t_code = Table([[Paragraph(f"<font face='Courier' size='6.5'>{code_text.replace(chr(10), '<br/>').replace(' ', '&nbsp;')}</font>", code_snippet)]], colWidths=[532])
    t_code.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E0")),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_code)
    story.append(Spacer(1, 6))

    # --- SECTION 8 ---
    story.append(Paragraph("8. Formal Data Citations, Academic References & Engineering Sign-Off", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=PRIMARY, spaceBefore=1, spaceAfter=4))
    
    citations = (
        "<b>1. NASA SRTM:</b> Farr, T. G., et al. (2007). The Shuttle Radar Topography Mission. <i>Rev. Geophys.</i>, 45, RG2004.<br/>"
        "<b>2. NASA LRO LOLA:</b> Smith, D. E., et al. (2010). Initial observations from LOLA on board LRO. <i>Geophys. Res. Lett.</i>, 37, L18204.<br/>"
        "<b>3. NASA MGS MOLA:</b> Smith, D. E., et al. (2001). Mars Orbiter Laser Altimeter experiment summary. <i>J. Geophys. Res. Planets</i>, 106, 23689.<br/>"
        "<b>4. MGS TES Thermal Inertia:</b> Putzig, N. E., et al. (2005). Global thermal inertia and surface properties of Mars. <i>Icarus</i>, 173, 325.<br/>"
        "<b>5. LRO Diviner:</b> Bandfield, J. L., et al. (2011). Lunar rock abundance and regolith temperatures from Diviner. <i>J. Geophys. Res.</i>, 116, E00H02.<br/>"
        "<b>6. IAU Cartography:</b> Archinal, B. A., et al. (2018). Report of the IAU/IAG Working Group on Cartographic Coordinates. <i>Celest. Mech. Dyn. Astr.</i>, 130, 22."
    )
    story.append(Paragraph(citations, body_style))
    story.append(Spacer(1, 4))

    sign_data = [
        [
            Paragraph("<b>Prepared by:</b><br/><b>Abid T S</b><br/>Data Engineering & Pipeline Lead<br/>NASA Space Apps Team TerraNexus", meta_val),
            Paragraph("<b>Reviewed & Approved by:</b><br/><b>Zehra</b> (Scientific Criteria Lead)<br/><b>Harshil</b> (Comparison Engine Lead)<br/>NASA Space Apps Team TerraNexus", meta_val),
            Paragraph("<b>Pipeline Status:</b><br/><font color='#1C4532'><b>VERIFIED & OPERATIONAL</b></font><br/>58 / 58 Unit Tests Passing<br/>100% Real Flight Data", meta_val)
        ]
    ]
    t_sign = Table(sign_data, colWidths=[177, 185, 170])
    t_sign.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_ICE),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#BEE3F8")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E0")),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_sign)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Successfully generated PDF at: {output_path}")

if __name__ == "__main__":
    out_pdf = "F:/Sem5/nasa/04_Dataset_and_Sources_Register.pdf"
    if len(sys.argv) > 1:
        out_pdf = sys.argv[1]
    build_pdf(out_pdf)
