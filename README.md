# Assignment 02 — Automobile Sales Visualization

CISC7204, University of Macau. Coursework showcase from the supplied Module 05 final project materials for Xu Manyou's portfolio. This repository presents a separate reproduction using the course reference dataset.

## Question
How do average automobile sales differ between recession and non-recession observations in the course reference data, and how do annual averages vary over time?

## Data source and use
IBM Skills Network historical automobile sales practice dataset. The submitted notebook records that the original IBM download was unavailable and used a [public reference repository](https://github.com/TimonaL/Historical-Automobile-Sales-Analysis) copy instead: 528 rows, 1980–2023. The reference is educational data and is not independently verified as official economic statistics. No explicit redistribution license for the exact supplied file was established, so the raw CSV and the IBM instructional notebook are omitted. Retrieve the matching file from the original authorized coursework materials or the linked source if permitted.

Original IBM data URL: https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/historical_automobile_sales.csv

## Methods and findings
Use pandas to group by recession indicator and year and Matplotlib to communicate the differences. The notebook's visual analysis is summarized by two regenerated charts. Mean sales are 2,816.8 during non-recession observations and 648.5 during recession observations (course data units).

![Sales by recession status](recession_sales.png)

![Annual average sales](annual_sales.png)

These descriptive comparisons do not establish causation. Different periods and vehicle types may have different compositions. The data are a reference copy of the course dataset, and real-world generalization is limited.

## Run
Python 3.12: `python -m pip install -r requirements.txt`, then `python analysis.py /path/to/automobile-sales-reference-528.csv`. The script regenerates the images and prints group means. Successfully tested with the supplied 528-row CSV; the upstream download was not independently tested.
