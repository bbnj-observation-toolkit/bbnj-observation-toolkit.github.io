# 2.16 Charismatic Megafauna Tracking (e.g., mammals, seabirds, turtles, fishes)

*Contributing Authors: Sellanes Lopez, J.*

**Keywords:** Animal telemetry, satellite & acoustic tracking, migratory connectivity

## 2.16.1 Overview

Electronic tracking of marine mammals, seabirds, sea turtles and fishes (including sharks), via Argos/GPS satellite tags, pop-up archival tags (PSAT) and acoustic or radio transmitters, reveals movement, habitat use and connectivity, providing suitable information for area-based management and environmental impact assessment ([Hussey et al., 2015](https://doi.org/10.1126/science.1255642); [Dunn et al., 2019](https://doi.org/10.1098/rspb.2019.1472)). The overarching goal is to monitor, standardize, and integrate the movements of marine megafauna (mammals, seabirds, sea turtles and large fishes) to identify areas of species concentration (hotspots and multi-species aggregation areas), migratory corridors and connectivity nodes, and to detect changes in distribution, dispersal and movement ranges in response to ocean climate change, generating FAIR, policy-ready evidence for area-based management and conservation.

## 2.16.2 BBNJ Relevance

Many marine mammals, seabirds, sea turtles and large fishes spend much of their lives on the high seas and travel between international and national waters. Tracking shows where these animals go and how different ocean areas are connected, providing part of the best available science on which the Agreement relies (Art. 7(i)). Tracking data can help identify and map important areas for inclusion in proposals for marine protected areas and other area-based management tools (Art. 19.4). They are especially useful for showing an area’s importance for key life stages, threatened species and ecological connectivity (Annex I). For example, seabird tracking was the main basis for identifying a candidate high seas protected area in the Northeast Atlantic ([Davies et al., 2021](https://doi.org/10.1111/1365-2664.14032)). Repeated tracking can also help assess whether protected areas remain effective as species shift their distributions with climate change (Art. 26).

In environmental impact assessments, comparing animal movements with the location and timing of planned activities can help reveal which species may be exposed and where impacts may occur, including within national waters (Arts. 30–31). These data can also contribute to baseline information (Art. 33), the assessment of cumulative impacts (Art. 31), and the monitoring of approved activities (Art. 35). Because fishing and some other threats to these species are managed by other organizations, tracking can provide a shared evidence base for cooperation (Arts. 8, 22). Sharing the data through the Clearing-House Mechanism (Art. 51), along with equipment and training, can also support capacity-building and technology transfer, particularly for developing countries (Art. 44; Annex II)<mark>.</mark>

## 2.16.3 Common Observations/Technologies

Design the sampling considering: a) representativeness (Stratify deployments by sex, age/life stage, breeding status, colony and season); b) sample-size adequacy (whether the tracked sample saturates the population-level space use); c) temporal design for change detection (prioritize repeated, comparable deployments at the same colonies/sites across years and across contrasting climate conditions); d) time series with consistent protocols –not one-off campaigns, are what allow range shifts to be detected; and e) analytical pipeline (State-space filtering; hidden Markov models (HMM) or move-persistence models for behavior; kernel density estimation (KDE) and dynamic Brownian bridge movement models (dBBMM) for concentration areas; step-selection and habitat models with dynamic covariates for use and projection; network analysis for corridors; trend models for shifts in centroids, limits and phenology, all in version-controlled R/Python workflows).

## 2.16.4 Community Standards

For every deployment, record the full metadata: species (validated against WoRMS), individual ID, sex, life stage and body size, capture and attachment method, tag type and unique ID (Argos PTT number or acoustic transmitter code and frequency), programming and duty cycle, and the UTC date, time and position of deployment, plus release condition, and ideally a genetic/biopsy sample linked to the individual. When possible, add breeding status and colony/nest ID; tag mass as a percentage of body mass; attachment duration and fate (recovered, shed, failed); and post-release survival or resighting information.

Archive the tracking data itself with quality flags: Argos location classes or GPS/Fastloc fixes with error estimates and timestamps; archival depth, temperature and light-based geolocation for PSATs; and, for acoustic telemetry, every detection with receiver ID, station position and time –plus receiver deployment/recovery dates and, ideally, range-test and detection-efficiency information, without which absence of detections cannot be interpreted.

Add the layers needed for the climate and management objectives: co-located dynamic oceanographic covariates (from Copernicus Marine Service, satellite SST and ocean-colour products, or reanalyses), colony-based breeding and diet data if available, and human-use layers (fishing effort, shipping density, concessions, MPA boundaries). Keep the raw sensor data, not only processed positions.

## 2.16.5 Data Sharing Pathways

Publish openly and with DOIs: satellite and GPS tracks to Movebank (and the Movebank Data Repository; [Kays et al., 2022](https://doi.org/10.1111/2041-210X.13767)); acoustic detections to the Ocean Tracking Network and its regional nodes; and synthesize movement into the Migratory Connectivity in the Ocean (MiCO) system, which feeds CMS and BBNJ processes and links to the Clearing-House Mechanism. Archive code, derived layers, and figures in Zenodo or an institutional repository with a DOI, and link the dataset, code, and publication to each other.

## 2.16.6 What else should I keep in mind?

Follow ethics and permits (animal-welfare review, CITES where relevant), keep tag mass and drag within accepted limits for the taxon, and apply community standards: the International Bio-Logging Society / Ocean Tracking Network metadata framework, the Movebank data model and attribute dictionary, coordinated acoustic frequencies and transmitter codes to avoid collisions, and state-space filtering (e.g., aniMotum) to quality-control tracks and regularize them to a common time step.

Keep data FAIR and interoperable, document sample size and representativeness, and treat precise locations of threatened or heavily fished species, sharks and turtles especially, as sensitive, applying access controls or spatial generalization ([Sequeira et al., 2021](https://doi.org/10.1111/2041-210X.13593)).
