# templates_ext.py
# Template definitions used by nrm1_builder_modular.py
# Each key here must match the template_id referenced in nrm1_library.py

TEMPLATES = {
    # --- Structure / Frame ---
    "rc_column": {
        "label": "Reinforced concrete column",
        "fields": [
            {"key": "dimensions", "label": "Exact dimensions", "type": "text", "default": "600 × 600 mm section × 3.50 m height"},
            {"key": "strength", "label": "Concrete strength class", "type": "text", "default": "C32/40"},
            {"key": "ggbs_pct", "label": "GGBS substitution (%)", "type": "number", "default": 50, "min": 0, "max": 95, "step": 5},
            {"key": "rebar_density", "label": "Reinforcement density (kg/m³)", "type": "number", "default": 200, "min": 0, "max": 600, "step": 10},
            {"key": "rebar_type", "label": "Rebar type", "type": "select", "options": [
                "Electric Arc Furnace (EAF) steel with ≥ 98% recycled content",
                "Basic Oxygen Furnace (BOF) steel",
                "Other / specify in notes",
            ], "default": "Electric Arc Furnace (EAF) steel with ≥ 98% recycled content"},
            {"key": "construction_method", "label": "Construction method", "type": "select", "options": ["In-situ"], "default": "In-situ"},
            {"key": "plant_distance_km", "label": "Batching plant distance (km)", "type": "number", "default": 30, "min": 0, "max": 200, "step": 5},
            {"key": "formwork", "label": "Formwork system", "type": "select", "options": ["Reusable modular formwork", "Single-use plywood", "Other (reusable)"], "default": "Reusable modular formwork"},
            {"key": "formwork_reuses", "label": "Min. formwork reuses (≥)", "type": "number", "default": 20, "min": 1, "max": 100, "step": 1},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: reinforced concrete columns to {dimensions}, "
            "in {strength} with {ggbs_pct}% GGBS; reinforcement density {rebar_density} kg/m³ "
            "with {rebar_type}; {construction_method} using local batching plant (≤{plant_distance_km} km); "
            "formwork: {formwork} with ≥ {formwork_reuses} reuses."
        ),
        "included": [
            "Exact dimensions: {dimensions}",
            "Concrete strength class: {strength} with {ggbs_pct}% GGBS",
            "Reinforcement density: {rebar_density} kg/m³; type: {rebar_type}",
            "Construction method: {construction_method} using local batching plant (≤{plant_distance_km} km)",
            "Sustainability consideration: {formwork} with ≥ {formwork_reuses} reuses",
        ],
    },
    "rc_beam": {
        "label": "Reinforced concrete beam",
        "fields": [
            {"key": "dimensions", "label": "Exact dimensions (b×d×span)", "type": "text", "default": "300 × 600 mm × 7.5 m span"},
            {"key": "strength", "label": "Concrete strength class", "type": "text", "default": "C32/40"},
            {"key": "ggbs_pct", "label": "GGBS substitution (%)", "type": "number", "default": 50, "min": 0, "max": 95, "step": 5},
            {"key": "rebar_density", "label": "Reinforcement density (kg/m³)", "type": "number", "default": 160, "min": 0, "max": 600, "step": 10},
            {"key": "rebar_type", "label": "Rebar type", "type": "select", "options": [
                "Electric Arc Furnace (EAF) steel with ≥ 98% recycled content",
                "Basic Oxygen Furnace (BOF) steel",
                "Other / specify in notes",
            ], "default": "Electric Arc Furnace (EAF) steel with ≥ 98% recycled content"},
            {"key": "construction_method", "label": "Construction method", "type": "select", "options": ["In-situ"], "default": "In-situ"},
            {"key": "plant_distance_km", "label": "Batching plant distance (km)", "type": "number", "default": 30, "min": 0, "max": 200, "step": 5},
            {"key": "formwork", "label": "Formwork system", "type": "select", "options": ["Reusable modular formwork", "Table/flying form", "Single-use plywood"], "default": "Reusable modular formwork"},
            {"key": "formwork_reuses", "label": "Min. formwork reuses (≥)", "type": "number", "default": 20, "min": 1, "max": 100, "step": 1},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: in-situ RC beams to {dimensions}, in {strength} with {ggbs_pct}% GGBS; "
            "reinforcement density {rebar_density} kg/m³ ({rebar_type}); {construction_method} using local batching plant (≤{plant_distance_km} km); "
            "formwork: {formwork} with ≥ {formwork_reuses} reuses."
        ),
        "included": [
            "Exact dimensions: {dimensions}",
            "Concrete: {strength} with {ggbs_pct}% GGBS",
            "Reinforcement: {rebar_density} kg/m³; type: {rebar_type}",
            "Method: {construction_method} with plant (≤{plant_distance_km} km)",
            "Formwork: {formwork} with ≥ {formwork_reuses} reuses",
        ],
    },
    "rc_slab": {
        "label": "In-situ reinforced concrete slab",
        "fields": [
            {"key": "thickness", "label": "Slab thickness (mm)", "type": "number", "default": 250, "min": 100, "max": 500, "step": 10},
            {"key": "strength", "label": "Concrete strength class", "type": "text", "default": "C32/40"},
            {"key": "ggbs_pct", "label": "GGBS substitution (%)", "type": "number", "default": 50, "min": 0, "max": 95, "step": 5},
            {"key": "mesh", "label": "Mesh/top reinforcement", "type": "text", "default": "A252 mesh + bars as required"},
            {"key": "rebar_density", "label": "Reinforcement density (kg/m³)", "type": "number", "default": 120, "min": 0, "max": 600, "step": 10},
            {"key": "construction_method", "label": "Construction method", "type": "select", "options": ["In-situ"], "default": "In-situ"},
            {"key": "plant_distance_km", "label": "Batching plant distance (km)", "type": "number", "default": 30, "min": 0, "max": 200, "step": 5},
            {"key": "formwork", "label": "Formwork/soffit system", "type": "select", "options": ["Table/flying form", "Reusable modular formwork", "Single-use plywood"], "default": "Table/flying form"},
            {"key": "formwork_reuses", "label": "Min. formwork reuses (≥)", "type": "number", "default": 20, "min": 1, "max": 100, "step": 1},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: in-situ RC slab {thickness} mm thick, in {strength} with {ggbs_pct}% GGBS; "
            "reinforcement {mesh}, approx. {rebar_density} kg/m³; {construction_method} using local batching plant (≤{plant_distance_km} km); "
            "soffit/formwork: {formwork} with ≥ {formwork_reuses} reuses."
        ),
        "included": [
            "Slab thickness: {thickness} mm",
            "Concrete: {strength} with {ggbs_pct}% GGBS",
            "Reinforcement: {mesh}; ~{rebar_density} kg/m³",
            "Construction: {construction_method} with plant (≤{plant_distance_km} km)",
            "Formwork: {formwork} with ≥ {formwork_reuses} reuses",
        ],
    },
    "precast_column": {
        "label": "Precast concrete column",
        "fields": [
            {"key": "dimensions", "label": "Exact dimensions", "type": "text", "default": "450 × 450 mm section × 3.50 m height"},
            {"key": "strength", "label": "Concrete strength class", "type": "text", "default": "C50/60"},
            {"key": "ggbs_pct", "label": "Cement substitution (%)", "type": "number", "default": 40, "min": 0, "max": 80, "step": 5},
            {"key": "rebar_density", "label": "Reinforcement density (kg/m³)", "type": "number", "default": 140, "min": 0, "max": 600, "step": 10},
            {"key": "factory_distance_km", "label": "Factory distance (km)", "type": "number", "default": 120, "min": 0, "max": 1000, "step": 10},
            {"key": "mould_reuses", "label": "Steel mould reuses (≥)", "type": "number", "default": 50, "min": 1, "max": 200, "step": 1},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: precast concrete columns to {dimensions}, "
            "in {strength} with {ggbs_pct}% cement substitution; reinforcement ~{rebar_density} kg/m³; "
            "manufactured off-site (factory distance ≤{factory_distance_km} km) using reusable steel moulds (≥{mould_reuses} reuses)."
        ),
        "included": [
            "Exact dimensions: {dimensions}",
            "Concrete: {strength} with {ggbs_pct}% substitution",
            "Reinforcement density: {rebar_density} kg/m³",
            "Transport: factory distance ≤{factory_distance_km} km",
            "Moulds: reusable steel moulds (≥{mould_reuses} reuses)",
        ],
    },
    "steel_column": {
        "label": "Steel column",
        "fields": [
            {"key": "section", "label": "Section designation", "type": "text", "default": "UC 305×305×97"},
            {"key": "steel_grade", "label": "Steel grade", "type": "text", "default": "S355"},
            {"key": "steel_route", "label": "Steelmaking route", "type": "select", "options": ["EAF (recycled)", "BOF (primary)"], "default": "EAF (recycled)"},
            {"key": "recycled_pct", "label": "Recycled content (%)", "type": "number", "default": 95, "min": 0, "max": 100, "step": 5},
            {"key": "fire_protection", "label": "Fire protection", "type": "select", "options": ["Intumescent coating", "Cementitious spray", "Board encasement", "None"], "default": "Intumescent coating"},
            {"key": "coating", "label": "Shop coating", "type": "select", "options": ["Factory primer", "Galvanized", "None"], "default": "Factory primer"},
            {"key": "fabricator_distance_km", "label": "Fabricator distance (km)", "type": "number", "default": 80, "min": 0, "max": 1000, "step": 10},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: steel columns {section}, grade {steel_grade}; "
            "steelmaking route {steel_route} with ~{recycled_pct}% recycled content; fire protection {fire_protection}; shop coating {coating}; "
            "fabricator distance ≤{fabricator_distance_km} km."
        ),
        "included": [
            "Section: {section}, grade {steel_grade}",
            "Recycled content: {recycled_pct}% via {steel_route}",
            "Fire protection: {fire_protection}",
            "Coating: {coating}",
            "Transport: fabricator distance ≤{fabricator_distance_km} km",
        ],
    },
    "steel_beam": {
        "label": "Steel beam",
        "fields": [
            {"key": "section", "label": "Section designation", "type": "text", "default": "UB 610×229×125"},
            {"key": "steel_grade", "label": "Steel grade", "type": "text", "default": "S355"},
            {"key": "composite", "label": "Composite with slab?", "type": "select", "options": ["Yes", "No"], "default": "Yes"},
            {"key": "steel_route", "label": "Steelmaking route", "type": "select", "options": ["EAF (recycled)", "BOF (primary)"], "default": "EAF (recycled)"},
            {"key": "recycled_pct", "label": "Recycled content (%)", "type": "number", "default": 95, "min": 0, "max": 100, "step": 5},
            {"key": "fire_protection", "label": "Fire protection", "type": "select", "options": ["Intumescent coating", "Cementitious spray", "Board encasement", "None"], "default": "Intumescent coating"},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: steel beams {section}, grade {steel_grade}; composite action: {composite}; "
            "steel route {steel_route} (~{recycled_pct}% recycled); fire protection {fire_protection}."
        ),
        "included": [
            "Section: {section}, grade {steel_grade}",
            "Composite: {composite}",
            "Steel route: {steel_route} (~{recycled_pct}% recycled)",
            "Fire protection: {fire_protection}",
        ],
    },
    "composite_slab": {
        "label": "Composite steel deck slab",
        "fields": [
            {"key": "deck_type", "label": "Deck profile/type", "type": "text", "default": "60 mm trapezoidal galvanized steel deck"},
            {"key": "slab_thk", "label": "Overall slab thickness (mm)", "type": "number", "default": 150, "min": 100, "max": 350, "step": 10},
            {"key": "strength", "label": "Concrete strength class", "type": "text", "default": "C32/40"},
            {"key": "ggbs_pct", "label": "GGBS substitution (%)", "type": "number", "default": 40, "min": 0, "max": 95, "step": 5},
            {"key": "mesh", "label": "Mesh/top reinforcement", "type": "text", "default": "A142 mesh"},
            {"key": "studs", "label": "Shear connectors", "type": "text", "default": "19 mm studs @ 200 mm c/c"},
            {"key": "deck_recycled_pct", "label": "Deck recycled content (%)", "type": "number", "default": 80, "min": 0, "max": 100, "step": 5},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: composite slab with {deck_type}, overall depth {slab_thk} mm; "
            "concrete {strength} with {ggbs_pct}% GGBS; reinforcement {mesh}; shear connectors {studs}; deck recycled content ~{deck_recycled_pct}%."
        ),
        "included": [
            "Deck: {deck_type}",
            "Overall thickness: {slab_thk} mm",
            "Concrete: {strength} with {ggbs_pct}% GGBS",
            "Reinforcement: {mesh}",
            "Shear connectors: {studs}",
            "Deck recycled content: ~{deck_recycled_pct}%",
        ],
    },

    # --- Partitions / Walls / Facades ---
    "blockwork_partition": {
        "label": "Blockwork partition",
        "fields": [
            {"key": "thickness", "label": "Wall thickness (mm)", "type": "number", "default": 140, "min": 90, "max": 300, "step": 10},
            {"key": "density", "label": "Block density (kg/m³)", "type": "number", "default": 1450, "min": 650, "max": 2200, "step": 50},
            {"key": "mortar", "label": "Mortar type", "type": "text", "default": "CEM II mortar with 30% GGBS"},
            {"key": "recycled_aggr_pct", "label": "Recycled aggregate (%)", "type": "number", "default": 20, "min": 0, "max": 100, "step": 5},
            {"key": "acoustic", "label": "Acoustic rating (Rw dB)", "type": "number", "default": 45, "min": 30, "max": 70, "step": 1},
            {"key": "height", "label": "Height (m)", "type": "number", "default": 3.0, "min": 2.4, "max": 6.0, "step": 0.1},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: {thickness} mm blockwork (density ~{density} kg/m³) with {mortar}; "
            "recycled aggregate ~{recycled_aggr_pct}%; acoustic performance Rw {acoustic} dB; typical height {height} m."
        ),
        "included": [
            "Thickness: {thickness} mm; density ~{density} kg/m³",
            "Mortar: {mortar}",
            "Recycled aggregate: {recycled_aggr_pct}%",
            "Acoustics: Rw {acoustic} dB",
            "Height: {height} m",
        ],
    },
    "plasterboard_partition": {
        "label": "Plasterboard stud partition",
        "fields": [
            {"key": "stud", "label": "Stud gauge/type", "type": "text", "default": "70 mm metal studs"},
            {"key": "lining", "label": "Board lining", "type": "text", "default": "2×12.5 mm acoustic boards each side"},
            {"key": "insulation", "label": "Insulation (if any)", "type": "text", "default": "50 mm mineral wool in cavity"},
            {"key": "acoustic", "label": "Acoustic rating (Rw dB)", "type": "number", "default": 50, "min": 35, "max": 70, "step": 1},
            {"key": "fire", "label": "Fire rating (mins)", "type": "number", "default": 60, "min": 0, "max": 240, "step": 15},
            {"key": "recycled_gypsum_pct", "label": "Recycled gypsum content (%)", "type": "number", "default": 20, "min": 0, "max": 100, "step": 5},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: stud partition {stud} with {lining}; cavity {insulation}; "
            "acoustic Rw {acoustic} dB; fire rating {fire} minutes; boards with ~{recycled_gypsum_pct}% recycled gypsum."
        ),
        "included": [
            "Studs: {stud}",
            "Boards: {lining}",
            "Insulation: {insulation}",
            "Acoustics: Rw {acoustic} dB; Fire: {fire} mins",
            "Recycled gypsum content: ~{recycled_gypsum_pct}%",
        ],
    },
    "curtain_wall": {
        "label": "Curtain walling",
        "fields": [
            {"key": "system", "label": "System type", "type": "select", "options": ["Stick", "Unitised"], "default": "Unitised"},
            {"key": "frame", "label": "Frame material", "type": "select", "options": ["Aluminium", "Timber-aluminium hybrid"], "default": "Aluminium"},
            {"key": "al_rc_pct", "label": "Aluminium recycled content (%)", "type": "number", "default": 75, "min": 0, "max": 100, "step": 5},
            {"key": "glazing", "label": "Glazing build-up", "type": "text", "default": "DGU low-e with solar control"},
            {"key": "uvalue", "label": "U-value target (W/m²K)", "type": "number", "default": 1.3, "min": 0.5, "max": 3.0, "step": 0.1},
            {"key": "gvalue", "label": "g-value (solar factor)", "type": "number", "default": 0.35, "min": 0.2, "max": 0.7, "step": 0.01},
            {"key": "factory_distance_km", "label": "Factory distance (km)", "type": "number", "default": 250, "min": 0, "max": 2000, "step": 10},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: {system} curtain wall, {frame} frame (~{al_rc_pct}% recycled Al), glazing {glazing}; "
            "thermal performance U {uvalue} W/m²K, g-value {gvalue}; factory distance ≤{factory_distance_km} km."
        ),
        "included": [
            "System: {system}",
            "Frame: {frame} (~{al_rc_pct}% recycled Al)",
            "Glazing: {glazing}",
            "Performance: U {uvalue} W/m²K; g {gvalue}",
            "Transport: factory distance ≤{factory_distance_km} km",
        ],
    },
    "window": {
        "label": "External window",
        "fields": [
            {"key": "frame", "label": "Frame material", "type": "select", "options": ["Aluminium", "Timber", "uPVC"], "default": "Aluminium"},
            {"key": "al_rc_pct", "label": "Aluminium recycled content (%)", "type": "number", "default": 70, "min": 0, "max": 100, "step": 5},
            {"key": "glazing", "label": "Glazing build-up", "type": "text", "default": "DGU low-e"},
            {"key": "uvalue", "label": "U-value target (W/m²K)", "type": "number", "default": 1.4, "min": 0.6, "max": 3.0, "step": 0.1},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: windows with {frame} frames (~{al_rc_pct}% recycled for aluminium), glazing {glazing}; U {uvalue} W/m²K."
        ),
        "included": [
            "Frame: {frame} (~{al_rc_pct}% recycled if aluminium)",
            "Glazing: {glazing}",
            "Thermal: U {uvalue} W/m²K",
        ],
    },

    # --- Floors / Ceilings / Finishes ---
    "raised_floor": {
        "label": "Raised access floor",
        "fields": [
            {"key": "panel", "label": "Panel type", "type": "text", "default": "30 mm calcium sulphate core panels"},
            {"key": "finish", "label": "Top finish", "type": "text", "default": "Carpet tiles (tile format)"},
            {"key": "recycled_pct", "label": "Recycled content (%)", "type": "number", "default": 35, "min": 0, "max": 100, "step": 5},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: raised access floor with {panel}, finish {finish}; recycled content ~{recycled_pct}%."
        ),
        "included": [
            "Panels: {panel}",
            "Finish: {finish}",
            "Recycled content: ~{recycled_pct}%",
        ],
    },
    "suspended_ceiling": {
        "label": "Suspended ceiling (mineral fibre)",
        "fields": [
            {"key": "tile", "label": "Tile type", "type": "text", "default": "600×600 mm mineral fibre tiles"},
            {"key": "grid", "label": "Grid system", "type": "text", "default": "Exposed tee grid"},
            {"key": "recycled_pct", "label": "Recycled content (%)", "type": "number", "default": 60, "min": 0, "max": 100, "step": 5},
            {"key": "acoustic", "label": "Acoustic class (NRC)", "type": "text", "default": "0.85 NRC"},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: suspended ceiling with {tile} on {grid}; recycled content ~{recycled_pct}%; acoustic class {acoustic}."
        ),
        "included": [
            "Tiles: {tile}",
            "Grid: {grid}",
            "Recycled content: ~{recycled_pct}%",
            "Acoustic: {acoustic}",
        ],
    },

    # --- Roofs ---
    "flat_roof": {
        "label": "Flat roof waterproofing",
        "fields": [
            {"key": "system", "label": "System", "type": "select", "options": ["Hot melt", "Bituminous", "Single-ply"], "default": "Hot melt"},
            {"key": "insulation", "label": "Insulation type", "type": "select", "options": ["PIR", "Mineral wool", "XPS"], "default": "PIR"},
            {"key": "ins_thk", "label": "Insulation thickness (mm)", "type": "number", "default": 140, "min": 60, "max": 250, "step": 10},
            {"key": "uvalue", "label": "U-value target (W/m²K)", "type": "number", "default": 0.18, "min": 0.1, "max": 0.3, "step": 0.01},
            {"key": "recycled_pct", "label": "Recycled content of layers (%)", "type": "number", "default": 20, "min": 0, "max": 100, "step": 5},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: flat roof {system} with {insulation} insulation {ins_thk} mm, target U {uvalue} W/m²K; "
            "overall recycled content ~{recycled_pct}%."
        ),
        "included": [
            "Waterproofing: {system}",
            "Insulation: {insulation} {ins_thk} mm",
            "Thermal: U {uvalue} W/m²K",
            "Recycled content: ~{recycled_pct}%",
        ],
    },

    # --- Substructure ---
    "piles_bored": {
        "label": "Bored cast-in-place piles",
        "fields": [
            {"key": "diameter", "label": "Pile diameter (mm)", "type": "number", "default": 900, "min": 450, "max": 1800, "step": 50},
            {"key": "length", "label": "Typical length (m)", "type": "number", "default": 25, "min": 5, "max": 60, "step": 1},
            {"key": "strength", "label": "Concrete strength class", "type": "text", "default": "C32/40"},
            {"key": "ggbs_pct", "label": "GGBS substitution (%)", "type": "number", "default": 60, "min": 0, "max": 95, "step": 5},
            {"key": "rebar_density", "label": "Reinforcement density (kg/m³)", "type": "number", "default": 120, "min": 0, "max": 600, "step": 10},
            {"key": "plant_distance_km", "label": "Batching plant distance (km)", "type": "number", "default": 30, "min": 0, "max": 200, "step": 5},
            {"key": "spoil", "label": "Spoil treatment", "type": "select", "options": ["Reused on site", "Disposed off site"], "default": "Reused on site"},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: bored piles {diameter} mm dia., ~{length} m typical, in {strength} with {ggbs_pct}% GGBS; "
            "reinforcement ~{rebar_density} kg/m³; concrete supply (≤{plant_distance_km} km); spoil {spoil}."
        ),
        "included": [
            "Diameter/length: {diameter} mm / {length} m",
            "Concrete: {strength} with {ggbs_pct}% GGBS",
            "Reinforcement: ~{rebar_density} kg/m³",
            "Supply: batching plant (≤{plant_distance_km} km)",
            "Spoil: {spoil}",
        ],
    },
    "pile_caps": {
        "label": "Pile caps",
        "fields": [
            {"key": "depth", "label": "Typical depth (mm)", "type": "number", "default": 900, "min": 300, "max": 2000, "step": 10},
            {"key": "strength", "label": "Concrete strength class", "type": "text", "default": "C32/40"},
            {"key": "ggbs_pct", "label": "GGBS substitution (%)", "type": "number", "default": 50, "min": 0, "max": 95, "step": 5},
            {"key": "rebar_density", "label": "Reinforcement density (kg/m³)", "type": "number", "default": 180, "min": 0, "max": 600, "step": 10},
            {"key": "formwork", "label": "Formwork", "type": "select", "options": ["Reusable modular", "Single-use plywood"], "default": "Reusable modular"},
            {"key": "formwork_reuses", "label": "Min. formwork reuses (≥)", "type": "number", "default": 20, "min": 1, "max": 100, "step": 1},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: pile caps, typical depth {depth} mm, in {strength} with {ggbs_pct}% GGBS; "
            "reinforcement ~{rebar_density} kg/m³; formwork {formwork} (≥{formwork_reuses} reuses)."
        ),
        "included": [
            "Depth: {depth} mm",
            "Concrete: {strength} with {ggbs_pct}% GGBS",
            "Rebar: ~{rebar_density} kg/m³",
            "Formwork: {formwork} (≥{formwork_reuses} reuses)",
        ],
    },
    "ground_beams": {
        "label": "Ground beams",
        "fields": [
            {"key": "dimensions", "label": "Typical dimensions (b×d)", "type": "text", "default": "600 × 900 mm"},
            {"key": "strength", "label": "Concrete strength class", "type": "text", "default": "C32/40"},
            {"key": "ggbs_pct", "label": "GGBS substitution (%)", "type": "number", "default": 50, "min": 0, "max": 95, "step": 5},
            {"key": "rebar_density", "label": "Reinforcement density (kg/m³)", "type": "number", "default": 180, "min": 0, "max": 600, "step": 10},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: in-situ RC ground beams {dimensions}, {strength} with {ggbs_pct}% GGBS; rebar ~{rebar_density} kg/m³."
        ),
        "included": [
            "Dimensions: {dimensions}",
            "Concrete: {strength} with {ggbs_pct}% GGBS",
            "Rebar: ~{rebar_density} kg/m³",
        ],
    },
    "basement_slab": {
        "label": "Basement slab",
        "fields": [
            {"key": "thickness", "label": "Thickness (mm)", "type": "number", "default": 350, "min": 200, "max": 1000, "step": 10},
            {"key": "strength", "label": "Concrete strength class", "type": "text", "default": "C35/45"},
            {"key": "ggbs_pct", "label": "GGBS substitution (%)", "type": "number", "default": 60, "min": 0, "max": 95, "step": 5},
            {"key": "waterproof_grade", "label": "Waterproofing grade (BS 8102)", "type": "select", "options": ["Grade 1", "Grade 2", "Grade 3"], "default": "Grade 2"},
            {"key": "rebar_density", "label": "Reinforcement density (kg/m³)", "type": "number", "default": 130, "min": 0, "max": 600, "step": 10},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: basement slab {thickness} mm, {strength} with {ggbs_pct}% GGBS; "
            "waterproofing to {waterproof_grade}; rebar ~{rebar_density} kg/m³."
        ),
        "included": [
            "Thickness: {thickness} mm",
            "Concrete: {strength} with {ggbs_pct}% GGBS",
            "Waterproofing: {waterproof_grade}",
            "Rebar: ~{rebar_density} kg/m³",
        ],
    },
    "basement_walls": {
        "label": "Basement walls",
        "fields": [
            {"key": "thickness", "label": "Thickness (mm)", "type": "number", "default": 450, "min": 200, "max": 1200, "step": 10},
            {"key": "strength", "label": "Concrete strength class", "type": "text", "default": "C35/45"},
            {"key": "ggbs_pct", "label": "GGBS substitution (%)", "type": "number", "default": 60, "min": 0, "max": 95, "step": 5},
            {"key": "waterproof_grade", "label": "Waterproofing grade (BS 8102)", "type": "select", "options": ["Grade 1", "Grade 2", "Grade 3"], "default": "Grade 2"},
            {"key": "rebar_density", "label": "Reinforcement density (kg/m³)", "type": "number", "default": 180, "min": 0, "max": 600, "step": 10},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: basement walls {thickness} mm, {strength} with {ggbs_pct}% GGBS; waterproofing {waterproof_grade}; rebar ~{rebar_density} kg/m³."
        ),
        "included": [
            "Thickness: {thickness} mm",
            "Concrete: {strength} with {ggbs_pct}% GGBS",
            "Waterproofing: {waterproof_grade}",
            "Rebar: ~{rebar_density} kg/m³",
        ],
    },

    # --- External works ---
    "pavement": {
        "label": "External pavement",
        "fields": [
            {"key": "type", "label": "Pavement type", "type": "select", "options": ["Asphalt", "Block paving", "Permeable paving", "Concrete hardstanding"], "default": "Permeable paving"},
            {"key": "recycled_aggr_pct", "label": "Recycled aggregate (%)", "type": "number", "default": 30, "min": 0, "max": 100, "step": 5},
            {"key": "subbase", "label": "Sub-base", "type": "text", "default": "Type 3 recycled sub-base"},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: {type} with {subbase}; recycled aggregate ~{recycled_aggr_pct}%."
        ),
        "included": [
            "Type: {type}",
            "Sub-base: {subbase}",
            "Recycled aggregate: ~{recycled_aggr_pct}%",
        ],
    },

    # --- MEP / Services ---
    "ahu": {
        "label": "Air handling unit",
        "fields": [
            {"key": "airflow", "label": "Airflow (m³/s)", "type": "number", "default": 6.0, "min": 0.5, "max": 50.0, "step": 0.1},
            {"key": "sfp", "label": "Specific fan power (W/l/s)", "type": "number", "default": 1.6, "min": 0.8, "max": 3.0, "step": 0.1},
            {"key": "heat_recovery", "label": "Heat recovery type / efficiency", "type": "text", "default": "Thermal wheel ~75%"},
            {"key": "casing", "label": "Casing class", "type": "text", "default": "L2/M2/F9"},
            {"key": "steel_rc_pct", "label": "Casing recycled steel (%)", "type": "number", "default": 60, "min": 0, "max": 100, "step": 5},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: AHU airflow {airflow} m³/s, SFP {sfp} W/l/s; heat recovery {heat_recovery}; casing {casing}; recycled steel ~{steel_rc_pct}%."
        ),
        "included": [
            "Airflow: {airflow} m³/s; SFP {sfp} W/l/s",
            "Heat recovery: {heat_recovery}",
            "Casing class: {casing}",
            "Recycled steel: ~{steel_rc_pct}%",
        ],
    },
    "ductwork": {
        "label": "Ductwork",
        "fields": [
            {"key": "material", "label": "Material", "type": "select", "options": ["Galvanized steel", "Pre-insulated", "Stainless steel"], "default": "Galvanized steel"},
            {"key": "length", "label": "Typical length (m)", "type": "number", "default": 100, "min": 10, "max": 2000, "step": 10},
            {"key": "insulation", "label": "Insulation", "type": "text", "default": "Mineral wool to meet Part L"},
            {"key": "rc_pct", "label": "Recycled content (%)", "type": "number", "default": 40, "min": 0, "max": 100, "step": 5},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: {material} ductwork approx. {length} m; insulation {insulation}; recycled content ~{rc_pct}%."
        ),
        "included": [
            "Material: {material}",
            "Length: ~{length} m",
            "Insulation: {insulation}",
            "Recycled content: ~{rc_pct}%",
        ],
    },
    "heat_pump": {
        "label": "Air/Water heat pump",
        "fields": [
            {"key": "capacity", "label": "Capacity (kW)", "type": "number", "default": 200, "min": 10, "max": 2000, "step": 10},
            {"key": "scop", "label": "Seasonal COP", "type": "number", "default": 3.5, "min": 2.0, "max": 6.0, "step": 0.1},
            {"key": "refrigerant", "label": "Refrigerant (GWP)", "type": "text", "default": "R-32 (GWP 675)"},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: heat pump {capacity} kW with SCOP {scop}; refrigerant {refrigerant}."
        ),
        "included": [
            "Capacity: {capacity} kW",
            "Seasonal COP: {scop}",
            "Refrigerant: {refrigerant}",
        ],
    },
    "electrical_lvdist": {
        "label": "LV distribution",
        "fields": [
            {"key": "busbar", "label": "Busbar/trunking type", "type": "text", "default": "Aluminium-cased busbar trunking"},
            {"key": "rc_pct", "label": "Recycled content (%)", "type": "number", "default": 50, "min": 0, "max": 100, "step": 5},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: LV distribution using {busbar}; recycled content ~{rc_pct}%."
        ),
        "included": [
            "Busbar/trunking: {busbar}",
            "Recycled content: ~{rc_pct}%",
        ],
    },
    "lift": {
        "label": "Lift (passenger)",
        "fields": [
            {"key": "duty", "label": "Duty (persons / kg)", "type": "text", "default": "13-person / 1000 kg"},
            {"key": "speed", "label": "Speed (m/s)", "type": "number", "default": 1.6, "min": 0.5, "max": 6.0, "step": 0.1},
            {"key": "regen", "label": "Regenerative drive", "type": "select", "options": ["Yes", "No"], "default": "Yes"},
            {"key": "steel_rc_pct", "label": "Cab/structure recycled steel (%)", "type": "number", "default": 50, "min": 0, "max": 100, "step": 5},
        ],
        "sentence": (
            "NRM1 — {element} / {subelement} / {item}: passenger lift {duty}, speed {speed} m/s; regenerative drive: {regen}; recycled steel ~{steel_rc_pct}%."
        ),
        "included": [
            "Duty: {duty}; Speed: {speed} m/s",
            "Regenerative drive: {regen}",
            "Recycled steel: ~{steel_rc_pct}%",
        ],
    },
}
