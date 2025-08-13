# nrm1_library.py
# Dramatically expanded NRM1 library map.
# NOTE: Each leaf item maps to a template_id from templates_ext.TEMPLATES.
# Where a perfect template does not yet exist, the closest available template is used as a placeholder.
# You can add new templates and swap the mapping later without changing the UI logic.

NRM1_LIBRARY = {
    "Preliminaries": {
        "Project preliminaries": {
            "Preliminaries (time-related)": "prelims_time_related",
            "Temporary works (scaffolds/hoardings)": "prelims_temp_works",
            "Traffic management & logistics": "prelims_traffic_logistics",
            "Sustainability reporting & metering": "prelims_sustainability_reporting",
            "Commissioning management prelims": "prelims_commissioning_mgmt",
        },
        "Management & site setup": {
            "Site establishment (welfare, offices)": "prelims_site_establishment",
            "Hoardings and gates": "prelims_hoardings_gates",
            "Cranage & lifting prelims": "prelims_cranage",
            "Environmental monitoring": "prelims_environmental_monitoring",
        },
    },

    "Facilitating works": {
        "Demolitions & site prep": {
            "Soft strip": "pavement",
            "Demolition (superstructure)": "pavement",
            "Demolition (substructure)": "pavement",
            "Asbestos removal (allowance)": "pavement",
            "Tree protection & removal": "pavement",
            "Site clearance": "pavement",
            "Remediation (contaminated soils)": "pavement",
        },
        "Temporary works": {
            "Sheet piling (temporary)": "pavement",
            "Propping & shoring": "pavement",
            "Dewatering system": "pavement",
        },
    },

    "Substructure": {
        "Earthworks": {
            "Bulk excavation": "pavement",
            "Reduced level dig": "pavement",
            "Cart-away to licensed tip": "pavement",
            "Engineered backfill": "pavement",
        },
        "Foundations": {
            "Bored piles (temporary cased)": "piles_bored",
            "Bored piles (rock socketed)": "piles_bored",
            "CFA piles": "piles_bored",
            "Mini-piles": "piles_bored",
            "Pile caps (single)": "pile_caps",
            "Pile caps (combined)": "pile_caps",
            "Ground beams (tie beams)": "ground_beams",
            "Ground beams (edge beams)": "ground_beams",
            "Raft foundation": "basement_slab",
            "Pad foundations (RC)": "pile_caps",
        },
        "Basement": {
            "Basement excavation": "pavement",
            "Base slab (waterproof)": "basement_slab",
            "Retaining walls (in-situ RC)": "basement_walls",
            "Liner wall (secondary)": "basement_walls",
            "Capping beam": "ground_beams",
            "Lift pit": "basement_slab",
            "Sump & pump chamber": "basement_slab",
        },
        "Underground drainage": {
            "Surface water pipes & manholes": "pavement",
            "Foul water pipes & manholes": "pavement",
            "Attenuation tank / crate system": "pavement",
            "Oil interceptors / separators": "pavement",
        },
    },

    "Superstructure": {
        "Frame": {
            "RC columns (rectangular)": "rc_column",
            "RC columns (circular)": "rc_column",
            "RC beams (primary)": "rc_beam",
            "RC beams (secondary)": "rc_beam",
            "RC slabs (flat slab)": "rc_slab",
            "RC slabs (with drop panels)": "rc_slab",
            "Shear walls (RC)": "rc_slab",
            "Transfer slab": "rc_slab",
            "Steel columns (UC)": "steel_column",
            "Steel beams (UB)": "steel_beam",
            "Cellular beams": "steel_beam",
            "Steel trusses": "steel_beam",
            "Composite metal deck slab": "composite_slab",
            "Precast columns": "precast_column",
            "Precast beams": "precast_column",
            "Precast slabs (hollowcore)": "composite_slab",
        },
        "Upper floors": {
            "In-situ RC slabs (typical)": "rc_slab",
            "Composite deck slabs (typical)": "composite_slab",
            "Raised access floors": "raised_floor",
            "Screed to floors": "raised_floor",      # placeholder
        },
        "Stairs & ramps": {
            "In-situ RC stairs": "rc_slab",
            "Precast stair flights": "precast_column",
            "Steel stairs": "steel_beam",
            "Balustrades (glass/steel)": "steel_beam",
            "Ramps (in-situ RC)": "rc_slab",
        },
        "Roofs": {
            "Flat roof (hot melt)": "flat_roof",
            "Flat roof (bituminous)": "flat_roof",
            "Flat roof (single-ply)": "flat_roof",
            "Green roof (extensive)": "flat_roof",
            "Green roof (intensive)": "flat_roof",
            "Roof plant upstands": "rc_slab",
            "Roof safety (mansafe/guardrails)": "steel_beam",
            "Solar PV array (roof-mounted)": "flat_roof",
        },
        "External walls": {
            "Curtain wall (stick)": "curtain_wall",
            "Curtain wall (unitised)": "curtain_wall",
            "Windows (aluminium DGU)": "window",
            "Windows (aluminium TGU)": "window",
            "Windows (timber)": "window",
            "Doors (aluminium)": "window",
            "Rainscreen cladding (ventilated)": "curtain_wall",
            "Brickwork cavity wall": "blockwork_partition",   # placeholder
            "Blockwork outer leaf": "blockwork_partition",
        },
        "Internal walls & partitions": {
            "Blockwork 100 mm": "blockwork_partition",
            "Blockwork 140 mm": "blockwork_partition",
            "Blockwork 215 mm": "blockwork_partition",
            "Stud partitions 30/30": "plasterboard_partition",
            "Stud partitions 60/60": "plasterboard_partition",
            "Stud partitions 120/120": "plasterboard_partition",
            "Acoustic partitions (Rw 50+)": "plasterboard_partition",
            "Shaftwall system": "plasterboard_partition",
            "Internal doors (allowance)": "plasterboard_partition",
        },
        "Internal finishes": {
            "Raised access floor (office)": "raised_floor",
            "Suspended ceilings (600×600)": "suspended_ceiling",
            "Suspended ceilings (hybrid open)": "suspended_ceiling",
            "Floor finish — carpet tiles": "raised_floor",
            "Floor finish — vinyl": "raised_floor",
            "Floor finish — porcelain tiles": "raised_floor",
            "Skirtings & trims": "raised_floor",
            "Wall finishes — paint": "plasterboard_partition",
        },
    },

    "Fittings, furnishings & equipment": {
        "Joinery & fittings": {
            "Tea points / kitchenette allowance": "raised_floor",
            "Bench seating / joinery": "raised_floor",
            "Lockers & storage": "raised_floor",
            "Signage & wayfinding": "raised_floor",
        }
    },

    "Building services": {
        "Mechanical (HVAC)": {
            "Air handling units (supply & extract)": "ahu",
            "Air handling units (supply only)": "ahu",
            "Heat recovery units": "ahu",
            "Ductwork (low pressure)": "ductwork",
            "Ductwork (medium pressure)": "ductwork",
            "Air source heat pumps (AWHP)": "heat_pump",
            "Water source heat pumps (WSHP)": "heat_pump",
            "Chillers / heat pumps (reversible)": "heat_pump",
        },
        "Piped services": {
            "LTHW primary pipework": "ductwork",   # placeholder
            "CHW primary pipework": "ductwork",    # placeholder
            "BCW/HWS distribution": "ductwork",    # placeholder
            "Gas pipework (if applicable)": "ductwork",
            "Sprinkler mains & heads": "ductwork",
        },
        "Electrical": {
            "LV switchgear & panels": "electrical_lvdist",
            "Risers & sub-mains cabling": "electrical_lvdist",
            "Busbar trunking": "electrical_lvdist",
            "Cable tray & containment": "electrical_lvdist",
            "General lighting (LED)": "electrical_lvdist",
            "Emergency lighting": "electrical_lvdist",
            "Small power": "electrical_lvdist",
            "Photovoltaic array": "electrical_lvdist",
            "EV chargers": "electrical_lvdist",
        },
        "Controls & BMS": {
            "BMS head-end & outstations": "electrical_lvdist",
            "Meters & sub-metering": "electrical_lvdist",
        },
        "Vertical transportation": {
            "Passenger lifts (13-person)": "lift",
            "Goods lift": "lift",
            "Fire-fighting lift": "lift",
        },
        "Public health": {
            "Above ground drainage": "ductwork",
            "Below ground drainage (internal to building)": "ductwork",
            "Rainwater pipework": "ductwork",
            "Sanitaryware (provisional)": "ductwork",
        },
        "Fire protection": {
            "Sprinkler systems": "ductwork",
            "Dry riser / wet riser": "ductwork",
            "Fire alarm system": "electrical_lvdist",
        },
    },

    "External works": {
        "Pavings & roads": {
            "Asphalt road construction": "pavement",
            "Concrete hardstanding": "pavement",
            "Block paving (conventional)": "pavement",
            "Permeable block paving": "pavement",
            "Footpaths": "pavement",
            "Kerbs & edgings": "pavement",
        },
        "Landscaping": {
            "Topsoil & planting": "pavement",
            "Trees & pits": "pavement",
            "Turfing / seeding": "pavement",
        },
        "Drainage": {
            "Surface water drainage": "pavement",
            "Foul drainage": "pavement",
            "Attenuation systems": "pavement",
            "Interceptor chambers": "pavement",
        },
        "Street furniture & fencing": {
            "Fencing & railings": "pavement",
            "Bollards / cycle stands": "pavement",
            "External lighting": "electrical_lvdist",
        },
    },
}
