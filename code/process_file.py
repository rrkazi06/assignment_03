"""
process_file.py — Part 2: one file of package descriptions, uploaded.

A Streamlit app that accepts an uploaded text file with one package description
per line, shows the total for every line, and writes the parsed packages to a
JSON file in the `data/` folder — `data/packaging1.txt` in, `data/packaging1.json`
out.

New here: an uploaded file arrives as **bytes**, not text, so it has to be
decoded before it can be split into lines. And a text file usually ends with a
newline, so the last "line" is empty and must be skipped rather than parsed.

Run it:  Run and Debug -> "Streamlit Run: Current File"   (see README Reference #1)
Test it: pytest tests/test_streamlit.py -k process_file
"""

# --- The page ---------------------------------------------------------------------
#
# Less scaffolding this time. The steps are described, but which widget and which
# function does each job — and what to call the result — is now yours to work out.
# `one_package.py` is your worked example for anything structural, and README
# Reference #4 and #5 cover the two things that are new here.

import streamlit as st
import json

from packaging_parser import calc_total_units, get_unit, parse_packaging

st.title("Process File of Packages")

uploaded_file = st.file_uploader(
    "Choose a text file:",
    type=["txt"],
    key="package_file"
)

if uploaded_file:
    file_contents = uploaded_file.getvalue().decode("utf-8")
    lines = file_contents.splitlines()

# 2. Every line: strip it, SKIP IT IF IT IS BLANK, parse it, keep the parsed package
#    in a list, and show the line with its total. Match this layout:
#
#        12 eggs in 1 carton / 3 cartons in 1 box ➡️ Total 📦 Size: 36 eggs
    packages = []

    for line in lines:
        line = line.strip()

        if line:
            package = parse_packaging(line)
            packages.append(package)

            total = calc_total_units(package)
            unit = get_unit(package)

            st.write(f"{line} ➡️ Total 📦 Size: {total} {unit}")

# 3. Write the list of parsed packages to data/<name>.json with json.dump, where
#    <name> is the uploaded file's name with .txt replaced by .json.
    output_filename = uploaded_file.name.replace(".txt", ".json")
    output_path = f"data/{output_filename}"

    with open(output_path, "w") as json_file:
        json.dump(packages, json_file)

# 4. Say what happened, exactly:
#
#        3 packages written to data/packaging1.json
    st.success(f"{len(packages)} packages written to {output_path}")