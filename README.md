# Healthcare Travel-Time Accessibility Analysis in Lagos State, Nigeria

**Author:** Olaribigbe Olamiposi  
**Project Date:** December 2026  
**Study Area:** Lagos State, Nigeria

## Project Overview

Healthcare accessibility is an important component of equitable urban development, public health planning and infrastructure provision. However, geographical proximity to healthcare facilities does not necessarily translate into effective accessibility, particularly in areas with limited road connectivity and uneven healthcare facility distribution.

This project evaluates healthcare accessibility across Lagos State using a custom road network dataset, estimated driving times, network-based service areas and Local Government Area (LGA) accessibility assessments.

Unlike conventional straight-line buffer analysis, this study incorporates road connectivity, road classification, estimated vehicle speeds and mapped one-way restrictions to model potential travel times to healthcare facilities.

## Final Analytical Map

![Healthcare Travel-Time Accessibility in Lagos State](outputs/Lagos_Healthcare_Travel_Time_A3.png)

[View the high-resolution PDF map](outputs/Lagos_Healthcare_Travel_Time_A3.pdf)

## Project Objectives

- Develop a custom routable road network for Lagos State.
- Estimate driving times using road classification and assumed vehicle speeds.
- Identify geographical areas within 5, 10, 15 and 30 minutes of mapped healthcare facilities.
- Identify areas outside modelled 30-minute healthcare coverage.
- Compare healthcare accessibility across all 20 LGAs.
- Calculate the fastest reachable healthcare facility routes from six illustrative starting locations.
- Communicate spatial inequalities through professional cartographic visualization.

## Study Area

The study covers Lagos State, southwestern Nigeria, comprising 20 Local Government Areas with varying levels of urbanization, transportation infrastructure and healthcare facility distribution.

The administrative study boundary covers approximately 3,760.19 km², including water bodies.

**Coordinate Reference System:** WGS 1984 UTM Zone 31N (EPSG:32631).

## Data Sources

| Dataset | Source | Application |
|---|---|---|
| Road network | OpenStreetMap | Network construction and routing |
| Healthcare facilities | OpenStreetMap | Healthcare destination locations |
| State boundary | geoBoundaries | Study area delineation |
| LGA boundaries | geoBoundaries | Administrative accessibility assessment |
| Basemap | Esri and contributing providers | Geographical reference |

## Software and Technologies

- ArcGIS Pro
- ArcGIS Network Analyst
- ArcPy
- Python
- Arcade
- SQL
- File Geodatabase
- GitHub

## Methodology

### 1. Data Preparation

Road and healthcare facility datasets were prepared for spatial analysis within Lagos State.

The original road dataset contained 89,845 features. Road classification filtering retained 87,153 potentially vehicle-accessible road features for network construction.

### 2. Custom Road Network Development

A custom network dataset was developed within a transportation feature dataset.

Road segments were assigned estimated vehicle speeds according to their road classifications.

Travel time was calculated using:

Travel Time (minutes) = Road Length (metres) × 60 / (Speed (km/h) × 1,000)

The network incorporated:

- Road connectivity
- Road classification
- Estimated driving speeds
- Travel-time impedance
- Mapped one-way restrictions
- Distance-based network costs

The network was built and tested using sample route calculations before conducting healthcare accessibility analysis.

### 3. Healthcare Service Area Analysis

A total of 493 healthcare facility locations were imported into the network analysis.

Of these, 492 were successfully located on the road network. One facility, Irede Primary Health Centre, was excluded because it could not be located within the configured network search tolerance.

Service areas were generated using estimated driving times toward healthcare facilities at the following thresholds:

- 5 minutes
- 10 minutes
- 15 minutes
- 30 minutes

The resulting polygons were dissolved by travel-time intervals and clipped to the Lagos State administrative boundary.

### 4. Accessibility Gap Analysis

The combined 30-minute healthcare coverage polygon was removed from the state boundary using spatial overlay analysis.

The resulting polygons represent geographical areas outside modelled 30-minute healthcare coverage.

### 5. LGA Accessibility Assessment

Tabulate Intersection was used to calculate healthcare coverage within each LGA.

The percentage of geographical coverage was calculated and classified into five accessibility categories.

| Coverage percentage | Classification |
|---|---|
| 0–20% | Very low coverage |
| Above 20–40% | Low coverage |
| Above 40–60% | Moderate coverage |
| Above 60–80% | High coverage |
| Above 80–100% | Very high coverage |

These categories are analytical classification intervals rather than official healthcare accessibility standards.

### 6. Closest Facility Analysis

Six hypothetical patient starting locations were established to demonstrate differences in estimated healthcare journey times.

The Closest Facility solver identified the fastest reachable mapped healthcare facility from each starting location using the custom driving-time model.

An initially unlocated sample origin labelled Epe was repositioned onto a mapped road before the final analysis.

All six sample routes were successfully generated.

## Results

### Statewide Healthcare Accessibility

| Indicator | Result |
|---|---:|
| Total study area | 3,760.19 km² |
| Area within 30-minute coverage | 1,230.89 km² |
| Area outside modelled coverage | 2,529.31 km² |
| Geographical coverage within 30 minutes | 32.73% |
| Geographical area outside coverage | 67.27% |
| Driving-road features | 87,153 |
| Mapped healthcare facilities | 493 |
| Successfully located facilities | 492 |
| LGAs assessed | 20 |

### Travel-Time Coverage Distribution

| Travel-time interval | Area (km²) | Study area (%) |
|---|---:|---:|
| 0–5 minutes | 438.92 | 11.67% |
| 5–10 minutes | 277.98 | 7.39% |
| 10–15 minutes | 153.63 | 4.09% |
| 15–30 minutes | 360.35 | 9.58% |
| Outside modelled coverage | 2,529.31 | 67.27% |

### Selected LGA Accessibility Results

| LGA | 30-minute geographical coverage |
|---|---:|
| Ajeromi/Ifelodun | 99.96% |
| Agege | 99.52% |
| Mushin | 99.32% |
| Alimosho | 90.22% |
| Ikorodu | 62.10% |
| Badagry | 37.14% |
| Apapa | 31.92% |
| Ibeju Lekki | 22.97% |
| Epe | 0.007% |

The results indicate substantial geographical variations in modelled healthcare accessibility between densely developed metropolitan areas and peripheral areas.

[View the complete LGA coverage dataset](data/LGA_Healthcare_Coverage.csv)

### Closest Facility Journey Results

| Sample origin | Network distance (km) | Estimated travel time (min) |
|---|---:|---:|
| Alimosho | 0.59 | 1.26 |
| Agege | 3.36 | 5.28 |
| Badagry | 5.86 | 12.15 |
| Ikorodu | 11.87 | 17.07 |
| Ibeju Lekki | 27.04 | 29.08 |
| Epe | 34.90 | 51.34 |

The mean estimated travel time across the six illustrative journeys was 19.36 minutes.

Five of the six sample journeys fell within the modelled 30-minute threshold.

[View the complete Closest Facility results](data/Closest_Facility_Results.csv)

## Key Findings

- Approximately 32.73% of the administrative study area falls within modelled 30-minute healthcare coverage.
- Healthcare accessibility is generally higher in densely developed metropolitan areas.
- Epe recorded the lowest modelled geographical coverage among the 20 LGAs.
- The sample origin labelled Epe recorded the longest estimated journey, at 51.34 minutes over 34.90 km.
- The Ibeju Lekki and Epe sample origins were assigned the same destination healthcare facility by the network solver.
- Road connectivity and the distribution of mapped healthcare facilities influence the observed accessibility patterns.

## Data Quality and Validation

The road network was assessed through geometry checks, road classification filtering, one-way attribute frequency analysis and sample route testing.

No geometry problems were reported by the Check Geometry tool.

A network location success rate of approximately 99.80% was achieved for the healthcare facility dataset.

An administrative boundary discrepancy affecting approximately 7.56 km² of coverage was identified during spatial quality assessment. Differences between state and LGA boundary representations should therefore be considered when comparing statewide and aggregated LGA coverage statistics.

The corrected Epe sample location requires final administrative boundary verification.

## Limitations

- OpenStreetMap healthcare facility and road datasets may be incomplete.
- Estimated vehicle speeds are based on road classifications rather than observed traffic conditions.
- Real-time traffic congestion, seasonal disruptions and road closures were not incorporated.
- One-way road restrictions depend on the completeness and accuracy of available attributes.
- Healthcare facility capacity, service availability, operating hours and quality of care were not assessed.
- Geographical coverage statistics include water bodies.
- Geographical coverage does not represent population coverage.
- The six sample journeys are illustrative and do not represent average travel times for their respective LGAs.
- Areas outside modelled coverage should not automatically be interpreted as areas without healthcare services.

## Planning Implications and Recommendations

The findings provide a preliminary spatial evidence base for healthcare infrastructure and transportation planning.

Potential applications include:

- Prioritizing further healthcare accessibility investigations in peripheral communities.
- Identifying potential locations for additional healthcare facilities.
- Assessing transportation connectivity in underserved areas.
- Supporting evidence-based healthcare infrastructure planning.
- Integrating population distribution and healthcare facility capacity into future accessibility assessments.
- Incorporating observed traffic speeds and updated healthcare facility inventories into future network models.

## Project Deliverables

| Deliverable | File |
|---|---|
| Final A3 analytical map | [PNG](outputs/Lagos_Healthcare_Travel_Time_A3.png) |
| High-resolution map | [PDF](outputs/Lagos_Healthcare_Travel_Time_A3.pdf) |
| ArcGIS Pro layout | [PAGX](outputs/Lagos_Healthcare_Travel_Time_A3.pagx) |
| LGA accessibility statistics | [CSV](data/LGA_Healthcare_Coverage.csv) |
| Closest Facility results | [CSV](data/Closest_Facility_Results.csv) |
| Automated layout generation | [Python script](scripts/Create_A3_Layout.py) |

The layout generation script requires ArcGIS Pro, ArcPy and the corresponding presentation maps. The PAGX may reference external spatial datasets and is not a standalone reproducible project.

## Technical Skills Demonstrated

Spatial Analysis · Network Analysis · Network Dataset Construction · Service Area Analysis · Closest Facility Analysis · Geoprocessing · Spatial Data Management · SQL · Python · ArcPy · Arcade · Geospatial Data Validation · Cartography · Healthcare Accessibility Modelling

## Conclusion

This study demonstrates the application of network-based geospatial analysis to healthcare accessibility assessment in Lagos State.

By combining road connectivity, estimated driving times, healthcare facility distribution and administrative coverage statistics, the analysis provides insights into geographical disparities in modelled healthcare accessibility and establishes a foundation for further population-based and infrastructure planning studies.

## Author

**Olaribigbe Olamiposi**

GIS & Geospatial Analysis | Spatial Data Analytics | Network Modelling | Cartography

**Project:** Healthcare Travel-Time Accessibility Analysis in Lagos State, Nigeria

**Date:** December 2026

Spatial analysis, network modelling, cartographic design and project documentation by Olaribigbe Olamiposi.

---

© 2026 Olaribigbe Olamiposi. Original analytical work and cartographic design. Third-party datasets remain subject to their respective licences and attribution requirements.
