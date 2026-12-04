import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Textile Testing Standards Quick Lookup",
    page_icon="🧵",
    layout="wide",
)

# Curated learning reference. Descriptions are concise summaries, not official standard text.
DATA = [
    # ISO
    {"Organization":"ISO","Standard":"ISO 139","Title":"Textiles — Standard atmospheres for conditioning and testing","Category":"Conditioning","Purpose":"Specifies standard atmospheric conditions used when conditioning and testing textile materials.","Material":"Fibres, yarns and fabrics","Keywords":"atmosphere humidity temperature conditioning"},
    {"Organization":"ISO","Standard":"ISO 105-C06","Title":"Textiles — Tests for colour fastness — Colour fastness to domestic and commercial laundering","Category":"Colour fastness","Purpose":"Evaluates colour fastness of textile materials during specified laundering procedures.","Material":"Dyed or printed textiles","Keywords":"washing laundering colour change staining"},
    {"Organization":"ISO","Standard":"ISO 105-X12","Title":"Textiles — Tests for colour fastness — Colour fastness to rubbing","Category":"Colour fastness","Purpose":"Assesses colour transfer from a textile surface by rubbing under specified conditions.","Material":"Dyed or printed textiles","Keywords":"rubbing crocking dry wet staining"},
    {"Organization":"ISO","Standard":"ISO 13934-1","Title":"Textiles — Tensile properties of fabrics — Part 1: Maximum force and elongation at maximum force using the strip method","Category":"Mechanical testing","Purpose":"Determines fabric maximum tensile force and elongation using the strip method.","Material":"Woven fabrics","Keywords":"tensile strength breaking force elongation strip"},
    {"Organization":"ISO","Standard":"ISO 13937-2","Title":"Textiles — Tear properties of fabrics — Part 2: Determination of tear force of trouser-shaped test specimens","Category":"Mechanical testing","Purpose":"Determines the tear force of fabric using trouser-shaped specimens.","Material":"Fabrics","Keywords":"tear strength tear force trouser"},
    {"Organization":"ISO","Standard":"ISO 13938-2","Title":"Textiles — Bursting properties of fabrics — Part 2: Pneumatic method for determination of bursting strength and bursting distension","Category":"Mechanical testing","Purpose":"Measures fabric bursting strength and distension using a pneumatic test method.","Material":"Knitted and other fabrics","Keywords":"bursting strength distension pneumatic"},
    {"Organization":"ISO","Standard":"ISO 12945-2","Title":"Textiles — Determination of fabric propensity to surface pilling, fuzzing or matting — Part 2: Modified Martindale method","Category":"Appearance testing","Purpose":"Assesses the tendency of a fabric surface to pill, fuzz or mat using a modified Martindale method.","Material":"Fabrics","Keywords":"pilling fuzzing matting martindale"},
    {"Organization":"ISO","Standard":"ISO 12947-2","Title":"Textiles — Determination of the abrasion resistance of fabrics by the Martindale method — Part 2: Determination of specimen breakdown","Category":"Appearance testing","Purpose":"Determines abrasion resistance by recording specimen breakdown in the Martindale test.","Material":"Fabrics","Keywords":"abrasion martindale breakdown wear"},
    {"Organization":"ISO","Standard":"ISO 2060","Title":"Textiles — Yarn from packages — Determination of linear density (mass per unit length) by the skein method","Category":"Yarn testing","Purpose":"Determines yarn linear density using a skein specimen and its mass and length.","Material":"Yarn","Keywords":"linear density yarn count skein tex"},
    {"Organization":"ISO","Standard":"ISO 2061","Title":"Textiles — Determination of twist in yarns — Direct counting method","Category":"Yarn testing","Purpose":"Determines the twist of yarn by direct counting.","Material":"Yarn","Keywords":"twist turns per metre tpm"},
    # ASTM
    {"Organization":"ASTM","Standard":"ASTM D5034","Title":"Breaking Strength and Elongation of Textile Fabrics (Grab Test)","Category":"Mechanical testing","Purpose":"Measures breaking strength and elongation of textile fabrics using the grab test procedure.","Material":"Textile fabrics","Keywords":"grab tensile breaking strength elongation"},
    {"Organization":"ASTM","Standard":"ASTM D5035","Title":"Breaking Force and Elongation of Textile Fabrics (Strip Method)","Category":"Mechanical testing","Purpose":"Measures breaking force and elongation of textile fabrics using the strip method.","Material":"Textile fabrics","Keywords":"strip tensile breaking force elongation"},
    {"Organization":"ASTM","Standard":"ASTM D3776/D3776M","Title":"Mass Per Unit Area (Weight) of Fabric","Category":"Fabric testing","Purpose":"Determines the mass per unit area of fabric (commonly reported as fabric weight or GSM).","Material":"Fabrics","Keywords":"GSM fabric weight mass area"},
    {"Organization":"ASTM","Standard":"ASTM D737","Title":"Air Permeability of Textile Fabrics","Category":"Comfort testing","Purpose":"Measures the rate of air flow through textile fabric under specified test conditions.","Material":"Textile fabrics","Keywords":"air permeability breathability airflow"},
    {"Organization":"ASTM","Standard":"ASTM D1776/D1776M","Title":"Conditioning and Testing Textiles","Category":"Conditioning","Purpose":"Provides procedures for conditioning textile materials before testing and for textile testing atmospheres.","Material":"Textile materials","Keywords":"conditioning atmosphere humidity testing"},
    {"Organization":"ASTM","Standard":"ASTM D1424","Title":"Tearing Strength of Fabrics by Falling-Pendulum (Elmendorf-Type) Apparatus","Category":"Mechanical testing","Purpose":"Measures the force required to propagate a tear using a falling-pendulum apparatus.","Material":"Fabrics","Keywords":"tear strength Elmendorf pendulum"},
    {"Organization":"ASTM","Standard":"ASTM D4966","Title":"Abrasion Resistance of Textile Fabrics (Martindale Abrasion Tester Method)","Category":"Appearance testing","Purpose":"Evaluates fabric abrasion resistance using a Martindale abrasion tester.","Material":"Textile fabrics","Keywords":"abrasion Martindale wear"},
    # AATCC
    {"Organization":"AATCC","Standard":"AATCC TM8","Title":"Colorfastness to Crocking: Crockmeter Method","Category":"Colour fastness","Purpose":"Evaluates colour transfer from a textile surface by rubbing with a crockmeter.","Material":"Colored textiles","Keywords":"crocking rubbing dry wet color transfer"},
    {"Organization":"AATCC","Standard":"AATCC TM16.3","Title":"Colorfastness to Light: Xenon-Arc","Category":"Colour fastness","Purpose":"Evaluates the colourfastness of textile materials to light exposure using a xenon-arc source.","Material":"Colored textiles","Keywords":"light fastness xenon arc fading"},
    {"Organization":"AATCC","Standard":"AATCC TM61","Title":"Colorfastness to Laundering: Accelerated","Category":"Colour fastness","Purpose":"Evaluates colourfastness to laundering using an accelerated laboratory procedure.","Material":"Dyed or printed textiles","Keywords":"laundering washing color change staining"},
    {"Organization":"AATCC","Standard":"AATCC TM22","Title":"Water Repellency: Spray Test","Category":"Performance testing","Purpose":"Assesses the water-repellent character of a fabric surface using a spray test.","Material":"Water-repellent fabrics","Keywords":"water repellency spray wetting"},
    {"Organization":"AATCC","Standard":"AATCC TM135","Title":"Dimensional Changes of Fabrics after Home Laundering","Category":"Dimensional stability","Purpose":"Measures dimensional changes in fabrics after specified home-laundering procedures.","Material":"Fabrics","Keywords":"shrinkage dimensional change laundering"},
    {"Organization":"AATCC","Standard":"AATCC TM195","Title":"Liquid Moisture Management Properties of Textile Fabrics","Category":"Comfort testing","Purpose":"Characterizes liquid moisture management behaviour of textile fabrics.","Material":"Textile fabrics","Keywords":"moisture management wicking liquid"},
]

df = pd.DataFrame(DATA)
st.title("🧵 Textile Testing Standards Quick Lookup")
st.caption("AI234 Capstone Project | Roll No. 25TE089 | Department of Textile Engineering, MUET Jamshoro")

st.markdown(
    "A searchable student reference for selected **ISO, ASTM and AATCC** textile testing standards. "
    "Search by standard number, test name, material, category or purpose."
)

with st.sidebar:
    st.header("Search & Filters")
    query = st.text_input("Search standards", placeholder="e.g. GSM, pilling, ISO 105...")
    orgs = st.multiselect("Organization", sorted(df["Organization"].unique()), default=sorted(df["Organization"].unique()))
    categories = st.multiselect("Testing category", sorted(df["Category"].unique()), default=sorted(df["Category"].unique()))
    st.divider()
    st.caption("Reference dataset: curated educational examples. Confirm current editions and full methods with the issuing organization.")

filtered = df[df["Organization"].isin(orgs) & df["Category"].isin(categories)].copy()
if query.strip():
    q = query.strip().lower()
    searchable = filtered.astype(str).apply(lambda col: col.str.lower().str.contains(q, regex=False)).any(axis=1)
    filtered = filtered[searchable]

c1, c2, c3 = st.columns(3)
c1.metric("Standards in reference", len(df))
c2.metric("Matching results", len(filtered))
c3.metric("Organizations", df["Organization"].nunique())

st.subheader("Standards directory")
if filtered.empty:
    st.info("No matching standard found. Try another keyword or clear one of the filters.")
else:
    display = filtered[["Organization", "Standard", "Title", "Category", "Material"]]
    st.dataframe(display, use_container_width=True, hide_index=True)

    st.subheader("Standard details")
    choices = filtered["Standard"].tolist()
    selected = st.selectbox("Select a standard to view its purpose", choices)
    record = filtered[filtered["Standard"] == selected].iloc[0]
    left, right = st.columns([1, 2])
    with left:
        st.markdown(f"### {record['Standard']}")
        st.write(f"**Organization:** {record['Organization']}")
        st.write(f"**Category:** {record['Category']}")
        st.write(f"**Material:** {record['Material']}")
    with right:
        st.markdown(f"**Title**")
        st.write(record["Title"])
        st.markdown("**Purpose**")
        st.write(record["Purpose"])
        st.markdown("**Search keywords**")
        st.write(record["Keywords"])

st.subheader("Organization overview")
overview = df.groupby("Organization").size().rename("Number of listed standards").reset_index()
st.bar_chart(overview.set_index("Organization"))

st.subheader("Download reference data")
csv = filtered.to_csv(index=False).encode("utf-8")
st.download_button(
    "⬇️ Download filtered standards as CSV",
    data=csv,
    file_name="25TE089_textile_testing_standards.csv",
    mime="text/csv",
)

with st.expander("About this project and responsible use"):
    st.markdown("""
    **Project purpose:** Help textile engineering students locate selected testing-standard
    identifiers and understand their general purpose.

    **Limitations & Responsible Use:** This is an educational quick-reference tool, not an
    official standards database and not a substitute for the complete published standard.
    Standard titles, editions, revisions, scope, specimen preparation, apparatus, test
    conditions and reporting requirements can change. The summaries are brief paraphrases.
    Always verify the latest edition, applicability and full procedure directly with ISO,
    ASTM International or AATCC before academic, laboratory, quality-control or commercial use.
    Do not use this app alone to certify product compliance or make safety-critical decisions.
    """)

st.caption("Prepared for AI234 | 25TE089 | Textile Engineering | MUET Jamshoro")
