# nrm1_builder_modular.py
# Streamlit app to generate NRM1-compliant descriptions (modular version)
# Save this file as nrm1_builder_modular.py
# Also create TWO sibling files in the same folder:
#   1) templates_ext.py   (contains TEMPLATES)
#   2) nrm1_library.py    (contains NRM1_LIBRARY)
# Then run:  streamlit run nrm1_builder_modular.py

import html
import io
import re
from datetime import datetime

import streamlit as st

# --------------------------- Page Config & Styles --------------------------- #
st.set_page_config(
    page_title="NRM1 Description Builder",
    page_icon="📘",
    layout="wide",
)

ASSUMPTION_BLUE = "#1e88e5"

CUSTOM_CSS = f"""
<style>
html, body, [class*="css"]  {{
  font-family: Inter, system-ui, -apple-system, Segoe UI, Roboto, Helvetica, Arial, "Apple Color Emoji", "Segoe UI Emoji";
}}
.small-note {{ font-size: 0.9rem; opacity: 0.75; }}
.card {{
  background: #ffffff;               /* light card for readability in dark theme */
  color: #0e1116;                    /* force readable text */
  border: 1px solid rgba(0,0,0,0.06);
  border-radius: 14px;
  padding: 18px 18px 6px 18px;
  box-shadow: 0 4px 14px rgba(0,0,0,0.04);
}}
.section-title {{ margin-top: .25rem; margin-bottom: .15rem; font-weight: 700; font-size: 1.05rem; letter-spacing: .2px; }}
.assumption-value {{ color: {ASSUMPTION_BLUE}; font-weight: 600; }}
.hr {{ height: 1px; background: rgba(0,0,0,.08); border: 0; margin: 12px 0 8px; }}
.footer-note {{ font-size: 0.8rem; opacity: .7; margin-top: 6px; }}
.stRadio > div {{ gap: 0.25rem; }}
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# --------------------------- Imports: templates & library --------------------------- #
try:
    from templates_ext import TEMPLATES
except Exception as e:
    st.error(
        """
        ⚠️ Couldn't import **TEMPLATES** from `templates_ext.py`.
        
        • Make sure a file named **templates_ext.py** sits next to this script.
        • It must define a dictionary variable named **TEMPLATES**.
        
        Download the module files (links are in the chat) and place them next to this script.
        """
    )
    st.exception(e)
    st.stop()

try:
    from nrm1_library import NRM1_LIBRARY
except Exception as e:
    st.error(
        """
        ⚠️ Couldn't import **NRM1_LIBRARY** from `nrm1_library.py`.
        
        • Make sure a file named **nrm1_library.py** sits next to this script.
        • It must define a dictionary variable named **NRM1_LIBRARY**.
        
        Download the module files (links are in the chat) and place them next to this script.
        """
    )
    st.exception(e)
    st.stop()

# --------------------------- Helper functions --------------------------- #

def wrap_value(val: str, is_assumption: bool) -> str:
    safe = html.escape(str(val))
    return f'<span class="assumption-value">{safe}</span>' if is_assumption else safe

FIELD_KEY_RE = re.compile(r"\{([a-zA-Z0-9_]+)\}")

def render_html_template(tmpl: str, values: dict, sources: dict) -> str:
    def repl(match):
        key = match.group(1)
        return wrap_value(values.get(key, ""), sources.get(key) == "QS assumption")
    # Don't escape the placeholders themselves; values are escaped inside wrap_value
    return FIELD_KEY_RE.sub(repl, html.escape(tmpl, quote=False))

def render_txt_template(tmpl: str, values: dict, sources: dict) -> str:
    def repl(match):
        key = match.group(1)
        v = str(values.get(key, ""))
        return f"[QS ASSUMPTION: {v}]" if sources.get(key) == "QS assumption" else v
    return FIELD_KEY_RE.sub(repl, tmpl)

# --------------------------- UI: Selection --------------------------- #
with st.sidebar:
    st.markdown("## 📘 NRM1 Selection")
    element = st.selectbox("Element", list(NRM1_LIBRARY.keys()))
    subelement = st.selectbox("Sub-element", list(NRM1_LIBRARY[element].keys()))
    items_map = NRM1_LIBRARY[element][subelement]
    item = st.selectbox("Item", list(items_map.keys()))
    template_id = items_map[item]

    st.markdown("---")
    st.markdown("**Export options**")
    include_timestamp = st.checkbox("Include timestamp in exported filename", value=True)

selection = {"element": element, "subelement": subelement, "item": item}

st.title("NRM1 Description Builder — Modular")
st.caption("Generate robust NRM1-compliant descriptions across a wide set of elements. QS assumptions render in blue.")

# --------------------------- Dynamic form renderer --------------------------- #

def render_form(template):
    values = {}
    sources = {}
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Inputs</div>', unsafe_allow_html=True)

    st.markdown(f"<div class='small-note'>Template: <b>{html.escape(template['label'])}</b></div>", unsafe_allow_html=True)

    cols = st.columns(2)
    i = 0
    for field in template["fields"]:
        c = cols[i % 2]
        with c:
            k = field["key"]
            label = field["label"]
            ftype = field["type"]
            default = field.get("default", "")
            if ftype == "text":
                values[k] = st.text_input(label, value=str(default))
            elif ftype == "number":
                # Decide whether this field wants floats (any arg is float or a non-integer step)
                default = field.get("default", 0)
                minv = field.get("min")
                maxv = field.get("max")
                step = field.get("step", 1)

                def _is_floaty(x):
                    return isinstance(x, float)

                wants_float = (
                    _is_floaty(default) or _is_floaty(minv) or _is_floaty(maxv) or _is_floaty(step)
                    or (isinstance(step, (int, float)) and float(step) != int(step))
                )

                def _cast(x):
                    if x is None:
                        return None
                    return float(x) if wants_float else int(x)

                # Build kwargs with consistent types; omit None keys
                ni_kwargs = {
                    "value": _cast(default),
                    "step": _cast(step if step is not None else (1.0 if wants_float else 1)),
                }
                if minv is not None:
                    ni_kwargs["min_value"] = _cast(minv)
                if maxv is not None:
                    ni_kwargs["max_value"] = _cast(maxv)

                # Optional: format for floats to keep the UI tidy
                # if wants_float:
                #     ni_kwargs["format"] = "%.3f"

                values[k] = st.number_input(label, **ni_kwargs)

            elif ftype == "select":
                options = field.get("options", [])
                default_opt = default if default in options else (options[0] if options else "")
                values[k] = st.selectbox(label, options, index=options.index(default_opt) if default_opt in options else 0)
            else:
                values[k] = st.text_input(label, value=str(default))

            sources[k] = st.radio("Source", ["Design team", "QS assumption"], horizontal=True, key=f"src_{k}")
        i += 1

    notes = st.text_area("Optional notes (scope qualifiers, interfaces, exclusions)", value="")

    st.markdown('</div>', unsafe_allow_html=True)
    return values, sources, notes

# --------------------------- Build description for any template --------------------------- #

def build_from_template(template_id: str, selection: dict, values: dict, sources: dict, notes: str):
    # Get template, fail gracefully if missing
    template = TEMPLATES.get(template_id)
    if template is None:
        st.error(f"Unknown template_id: {template_id}")
        # Return two empty strings so the caller can still unpack safely
        return "", ""

    # Merge values & sources with selection labels
    v_all = {**values, **selection}
    s_all = {
        **{k: sources.get(k, "Design team") for k in values.keys()},
        **{k: "Design team" for k in selection.keys()},
    }

    # Main sentence (HTML / TXT)
    sentence_html = render_html_template(template["sentence"], v_all, s_all)
    sentence_txt = render_txt_template(template["sentence"], v_all, s_all)

    # "What's included" as HTML list
    ul_html_items = []
    for line in template["included"]:
        if ":" in line:
            head, tail = line.split(":", 1)
            head_html = html.escape(head.strip())
            tail_html = render_html_template(tail.strip(), v_all, s_all)
            ul_html_items.append(f"<li><b>{head_html}:</b> {tail_html}</li>")
        else:
            ul_html_items.append(f"<li>{render_html_template(line, v_all, s_all)}</li>")
    ul_html = "<ul>" + "".join(ul_html_items) + "</ul>"

    # "What's included" as TXT list
    ul_txt = "\n".join(["- " + render_txt_template(line, v_all, s_all) for line in template["included"]])

    # Legend + notes
    legend_html = (
        '<div class="small-note">Values shown in '
        '<span class="assumption-value">blue</span> are QS assumptions; '
        'others are provided by the design team.</div>'
    )
    legend_txt = "Legend: values in [QS ASSUMPTION] are assumptions; others are by the design team."
    notes_html = f'<div class="footer-note"><b>Notes:</b> {html.escape(notes.strip())}</div>' if notes and notes.strip() else ""
    notes_txt = f"\n\nNotes: {notes.strip()}" if notes and notes.strip() else ""

    # Final HTML block
    html_out = f"""
<div class="card">
  <div class="section-title">NRM1 Description</div>
  <div>{sentence_html}</div>
  <div class="hr"></div>
  <div class="section-title">What’s included</div>
  {ul_html}
  {legend_html}
  {notes_html}
</div>
""".strip()

    # Final TXT block
    txt_out = "\n".join([
        "NRM1 Description",
        sentence_txt,
        "",
        "What’s included:",
        ul_txt,
        "",
        legend_txt,
        notes_txt,
    ]).strip()

    return html_out, txt_out

# --------------------------- Render form & preview --------------------------- #
active_template = TEMPLATES[template_id]
values, sources, notes = render_form(active_template)

html_out, txt_out = build_from_template(template_id, selection, values, sources, notes)

st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">Preview</div>', unsafe_allow_html=True)
st.markdown(html_out, unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# --------------------------- Export --------------------------- #
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">Export</div>', unsafe_allow_html=True)

basename = f"NRM1_{selection['element']}_{selection['subelement']}_{selection['item']}".replace(" ", "")
if include_timestamp:
    ts_suffix = datetime.now().strftime("-%Y%m%d-%H%M")
else:
    ts_suffix = ""

fname_html = f"{basename}{ts_suffix}.html"
fname_txt = f"{basename}{ts_suffix}.txt"

full_html_doc = f"""<!doctype html>
<html lang=\"en\"><head><meta charset=\"utf-8\"><title>{basename}</title>{CUSTOM_CSS}</head>
<body style=\"margin:24px;background:#f6f7fb;\">
{html_out}
</body></html>
"""

buf_html = io.BytesIO(full_html_doc.encode("utf-8"))
buf_txt = io.BytesIO(txt_out.encode("utf-8"))

colh, colt = st.columns(2)
with colh:
    st.download_button("⬇️ Download HTML (styled)", data=buf_html, file_name=fname_html, mime="text/html")
with colt:
    st.download_button("⬇️ Download TXT (plain)", data=buf_txt, file_name=fname_txt, mime="text/plain")

# Optional DOCX export if python-docx is installed
try:
    from docx import Document
    from docx.shared import Pt
    HAVE_DOCX = True
except Exception:
    HAVE_DOCX = False

if HAVE_DOCX:
    doc = Document()
    for line in txt_out.splitlines():
        p = doc.add_paragraph(line)
        try:
            p.style.font.size = Pt(10)
        except Exception:
            pass
    buf_docx = io.BytesIO()
    doc.save(buf_docx)
    buf_docx.seek(0)
    st.download_button("⬇️ Download DOCX", data=buf_docx, file_name=f"{basename}{ts_suffix}.docx", mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document")
else:
    st.caption("Install `python-docx` to enable DOCX export (conda-forge).")

st.markdown('</div>', unsafe_allow_html=True)

# --------------------------- Footer --------------------------- #
st.markdown(
    f"""
<div class=\"footer-note\">
This tool assembles NRM1-style descriptions and captures source provenance across a wide library. Extend templates/items in code to match your practice standard. © {datetime.now().year}
</div>
""",
    unsafe_allow_html=True,
)