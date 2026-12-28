# Nazca Plate Earthquake Analysis

I prepared earthquake, coastline, and plate-boundary records in Python for a three-person project in UBC EOSC 211. The full team is credited for the regional mapping, depth cross-section, and interpretation.

![Depth cross-section for synthetic earthquake groups, showing three medians and two estimated angles](synthetic-cross-section.png)

## Run the portfolio example

Install the dependencies with `python -m pip install -r requirements.txt`. Open [the notebook](nazca-demo.ipynb) and Run All, or use [the Python script](analyze_catalogue.py) with `python analyze_catalogue.py`. Both generate the cross-section and the [regional map](synthetic-regional-map.png).

The independently written, AI-assisted post-course demonstration reads a [synthetic catalogue](synthetic-catalogue.csv) of 17 invented events and selects 15 in a latitude band. It takes median distance and depth for each of three preset groups and computes the angle between neighbouring medians. The example angles are **21.39°** and **39.53°**. They describe the invented data. The estimates depend on the selected window and representative points and do not estimate a physical slab surface.

UBC EOSC 211 provided the lab context. The original course catalogue, coastline and boundary data were supplied through Canvas and remain with the private course work. The group notebook and its outputs are also kept outside this repository. The published case study describes my role and the original team findings.

[Original portfolio case study](https://kaziadithossain.com/projects/nazca-plate-dip) · [UBC EOSC 211](https://www.eoas.ubc.ca/node/261)
