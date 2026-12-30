# 7. Baited Camera Systems: Baited, Remote Underwater Video (BRUVs) (Benthic & Pelagic), Drop Cameras and Landers

*Contributing Authors: Howell, K., Motsenbocker, B., and Swanborn, D.*

**Keywords: Video, benthic, lander, species abundance, habitat classification**

## 7.1 Overview

Baited video methods (BRUVs and landers) record animals attracted to bait using cameras deployed on the seabed or suspended in the water column. Systems can be outfitted with either single cameras or stereo cameras. Single cameras support observation and relative abundance indices whereas calibrated stereo systems also support length measurements for biomass assessments. Systems may also be deployed unbaited.

## 7.2 BBNJ Relevance

Baited camera systems provide standardized observations of mobile benthic and pelagic species in areas beyond national jurisdiction. They can reveal species presence, relative abundance, diversity and behaviour, including organisms that may be difficult to observe using other methods. These data can help identify ecologically important areas and establish baselines for area-based management, environmental impact assessment and long-term monitoring, supporting evidence-based implementation of the BBNJ Agreement.

## 7.3 Common Observations/Technologies

### 7.3.1 Shallow BRUVs: benthic and pelagic

Follow the [**globally endorsed stereo-BRUVs field manual** (Langlois et al. 2020)](https://besjournals.onlinelibrary.wiley.com/doi/full/10.1111%2F2041-210X.13470) for demersal work, and the [pelagic BRUVs field manual (Bouchet et al.)](https://www.researchgate.net/publication/323470393_Marine_sampling_field_manual_for_pelagic_stereo-BRUVS_Baited_Remote_Underwater_Videos) for mid-water work. Both sit within the NESP Field Manuals for Marine Sampling in Australian Waters, developed with over 70 contributors from 30 agencies to provide a nationally consistent and defensible approach covering pre-survey planning, equipment preparation, field procedures, and on-board data acquisition. [Marine-sampling-field-manual](https://marine-sampling-field-manual.github.io/files/NESP-field-manuals-V2.pdf)[ResearchGate](https://www.researchgate.net/publication/323688921_Marine_sampling_field_manual_for_benthic_stereo-BRUVS_Baited_Remote_Underwater_Videos)

### 7.3.2 Deep-Sea BRUVs and landers

The main distinction from shallow-water BRUVs is the engineering needed to operate reliably at greater depths. Higher pressure, lower temperature and longer deployment times all influence the demands on cameras, lights, sensors, power supply and recovery method. The free-fall lander method, equipped with ballast to sink the vehicle, a release mechanism to jettison ballast and flotation to bring it back, with a payload of stills or video cameras plus temperature, salinity, pressure or current sensors — is the routine delivery system for baited cameras and traps in the deep sea. [Wiley Online Library](https://onlinelibrary.wiley.com/doi/10.1002/9781118332535.ch11)

Some engineering considerations:

-   Pick an established design rather than improvising: NIWA and Aberdeen/HADEEP landers, CSIRO DeepBRUVS, NRF-SAIAB, and the National Geographic Society system are all documented. The NGS design is deliberately low-cost and portable, a miniaturised 76 × 76 × 36 cm, 18 kg lander capable of observing to 6,000 m, developed because the form factor, power and cost of full-ocean-depth first-generation landers limited deployment opportunities. [Frontiers.](https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2020.601411/full)
-   Make sure to integrate redundant recovery methods (acoustic release plus timed burn-wire, VHF plus Iridium plus strobe), and pre-cruise pressure testing of every housing.
-   Prior to expeditions and deployments, check the whole system depth rating and confirm that components are suitable for the maximum planned depth and operating conditions. Where possible, integrate pressure, temperature and conductivity sensors, as well as current meters or ADCPs for reliable in-situ environmental information.
-   Stereo is increasingly feasible at depth and worth the effort for length measurements; if you can't calibrate at pressure, use parallel lasers for scale and say so explicitly.

### 7.3.3 Baited drop cameras

[:lucide-file-plus: Contribute missing content →](https://github.com/bbnj-observation-toolkit/bbnj-observation-toolkit.github.io/issues/new?template=2-missing-content.yml){ .contribution-button .missing }

## 7.4 Community Guidelines

### 7.4.1 Survey design

-   Match sampling to the question and stratify sampling across relevant variables.
-   Consider independence of deployments, separate sufficiently to avoid bait plume overlap
-   Standardise deployments in terms of bait type, camera, recording time and analysis protocols
-   **Don’t change the method mid-time-series.** Bait, bottom time, camera resolution and annotator can all shift MaxN. If you must change something, run a calibration overlap period and document it.

#### 7.4.1.1 Shallow BRUVs

Some key points:

-   Standard practice is ~60 minutes of bottom time and ~1 kg of crushed oily bait. There is no single standardised baitfish; the general rule is a locally sourced, sardine-type, soft-fleshed, oily bait, which also reduces the risk of translocating disease. Sardines/pilchards (*Sardinops sagax*) have been a staple of BRUV research in Australia and New Zealand because they produce consistent fish numbers among samples.
-   Space deployments far enough apart (commonly ≥250–500 m) that bait plumes don’t overlap within a session, and use a stratified-random design sized by a power analysis rather than opportunistic sites.

#### 7.4.1.2 Deep-sea BRUVs and landers

While there is no **specific deep-sea BRUVs or lander manual** equivalent to Langlois et al. 2020, its general survey and annotation principles still apply. In practice, you assemble the protocol from: the benthic stereo-BRUVs manual for the annotation and metadata side, and the free-fall lander literature for the engineering side.

Some key points:

-   **Plan for longer deployment times:** Deep-sea BRUVs and landers sample a **scavenger-dominated** assemblage, and times of arrival are typically considerably larger in shallower waters. Common practice is 4–12+ hours bottom time to allow slow-moving scavengers to arrive. Report actual bottom time from the pressure record, not planned time.

**Guidance needed:** Clarification of differences in scavenger arrival times between shallow-water and deep-sea deployments.
{ .contribution-prompt }

[:lucide-file-pen-line: Contribute additional guidance →](https://github.com/bbnj-observation-toolkit/bbnj-observation-toolkit.github.io/issues/new?template=1-content-update.yml){ .contribution-button .expand }

-   **Resolve bottom position, depth and in-situ environmental information when possible:** Surface positions can be used as proxies for locations but where possible use USBL to obtain reliable position. Accurate depth can be derived from pressure.
-   Keep bait **standardised in type and mass** across the survey (mackerel and tuna are common deep-sea choices) and record whether it was consumed, partially consumed or intact at recovery — bait removal rate is itself data.
-   **Use larger deployment spacing for independency.** Bait plume dynamics are highly variable. In low-current abyssal settings, a bait plume can extend for kilometres; in a canyon with strong flow, it may be tens of metres. For example, Minderoo-UWA Deep-Sea Research Centre and Inkfish use a minimum distance of 2km.

### 7.4.2 Biological observations (the primary product)

-   Identify taxa at the finest reliable level using a consistent label scheme, matched to WoRMS/ fishBase. Not just a local or common name.
-   **Record using MaxN** per taxon per deployment: the maximum number of individuals of a species visible in a single video frame. This is the community-standard relative abundance metric and should be reported for every deployment.
-   Use **stereo** rather than mono if length or biomass matters. Stereo-BRUVs require calibration to ensure accurate length measurements; calibrate before and after the survey with a calibration cube, and treat consistently high RMS as a calibration fault. The recommended RMS limit for a length measurement is 20 mm. [Pelagic-bruvs-field-manual](https://pelagic-bruvs-field-manual.github.io/files/Chapter-6_Pelagic-BRUV_Field-Manual_V2.pdf)[Wiley](https://besjournals.onlinelibrary.wiley.com/doi/10.1111/2041-210x.70287?af=R)
-   Length and biomass from stereo measurements (state whether fork, total, or standard length), plus the range and RMS error of each measurement.
-   Record the following where possible: time of first arrival, time-to-MaxN, sex/maturity where visible, behaviour, injuries, tags, and interactions.
-   Annotate in **EventMeasure** (fish) and **TransectMeasure** (habitat), or BIIGLE/VIAME if you need open-source. Apply one written annotation guide across all annotators.
-   Consider inter-annotator agreement: double-annotate ~10% of deployments and report the concordance.

#### 7.4.2.1 Deep-sea biological observations

**Little data is often available from these depths, so make the most of it!**

-   **Use temporal data:** time of first arrival per taxon, time-to-MaxN, residence time, staging/queueing behaviour, and departure.
-   Record **invertebrate scavengers** (lysianassoid amphipods, natant decapods, ophiuroids, gastropods); they are usually the numerically dominant arrivals and are routinely under-recorded. When not possible to record these numerically (e.g., swarms of amphipods), record the moment these were most abundant.
-   Record any **incidental fauna or sessile benthic fauna**, as these may be the only records of these specimens, certainly as depth increases (no MaxN).

### 7.4.3 Identification and reference imagery

-   **Identify to the lowest reliable taxonomic level using an accepted label scheme -** match accepted names to WoRMS where available. Where species-level identification is not possible, assign stable morphotaxon IDs (consider contributing to SMarTaR-ID - See previous section). Resist the pressure to name an organism to species level from video! A well-documented morphospecies with good imagery is more useful in ten years than a confident misidentification!
-   In addition to the label scheme, record all identifications in **open nomenclature,** following the community recommendations for image-based identifications.
-   **Maintain a reference catalogue:** save frame grabs for each morphotaxon preferably showing different angles and useful characters. Make sure the images can be linked to the deployment, source file and time stamp. If physical vouchers are collected, link them to the imagery. - See previous section on contribution to SMarTaR-ID.

### 7.4.4 QC and data management

-   Run automated QC before anything leaves your machine. When using EventMeasure, **CheckEM** is the open-source toolkit for this — it flags errors across metadata, annotations and measurements, adds zeros where a species was absent from a sample so absence data is retained, and formats the output for upload to GlobalArchive (Gibbons et al 2026) [**globalarchive.org**](http://globalarchive.org)
-   **Publish zeros and effort.** A dataset of presences only cannot be used for trend analysis, and this is the single most common thing lost in translation to OBIS.
-   **Version and archive raw video**, not just annotations; the dataset’s main long-term value is re-annotation with better taxonomy.
-   Provide the **raw imagery itself**, plus the annotation files, plus the calibration files. Annotations without the video are not reproducible. See previous section on sharing raw image-data.
-   **Data volume is a real constraint.** Plan terabyte-scale storage and a retention policy before the cruise, not after. Decide up front what gets archived at full resolution versus proxy resolution.
-   **Finally, think about downstream use from the start.** As the NGS group put it, systems should be designed so the data obtained is suitable for downstream use in EBV/EOV data product development and interoperable with existing survey methods, including apparently minor choices like placing the bait canister within the field of view to aid identification to the highest possible taxonomic resolution.

### 7.4.5 Deployment metadata

-   Use one deployment identifier. Sample/OpCode, campaign name, date and time in UTC, latitude/longitude with datum and GPS accuracy, depth, deployment and retrieval times, bottom/soak time actually achieved.
-   Bait type, mass, state (crushed/whole/frozen), and whether it was replaced.
-   Camera make/model/housing, resolution and frame rate, lens, orientation (horizontal/vertical), stereo base separation, and the calibration file used.
-   Recording configuration (interval recording or continuous recording)
-   Visibility, current, sea state, and the reason for any deployment being excluded.
-   Annotator name, annotation software and version, and the annotation protocol followed.

**Note:** *Deployment metadata is critically important though a common point of failure in BRUV data collection*

#### 7.4.5.1 Deep-sea deployment and environmental metadata

Below are a list of specific deployment and environmental metadata considerations:

-   **Additional sensors:** Deep-water BRUVs and landers may be equipped with pressure sensors, CTDs, current meters and/or ADCPs. When available, use metadata recorded from these instruments for accurate in-situ information
-   Positioning method: USBL/acoustic fix versus surface deployment position, and the estimated drift/landing error.
-   **Lighting**: wavelength, intensity, distance to the field of view, and duty cycle. Red versus white light changes which taxa approach.
-   **Recording schedule**: continuous video versus time-lapse stills, interval, and total autonomous duration. Systems vary widely CSIRO's DeepBRUVS, for example, can be deployed to 1 km for up to six months, releasing liquefied bait at intervals and recording up to 24 hours of footage in total. [CSIRO](https://www.csiro.au/en/research/natural-environment/oceans/deepbruvs)
-   Lander configuration: ballast mass and material, release mechanism, flotation, recovery aid, altitude of camera off the seafloor.

### 7.4.6 Environmental metadata

-   Where possible, provide an overview of the **benthic composition and relief scored** from the imagery using the [CATAMI](https://catami.org/) classification scheme or other recognised classification scheme (Biotope, Facies, Ecotype, Nature types, etc). and a standard complexity/relief scale, since one of the main advantages of baited stationary videoBRUVs is that fish and habitat come from the same frame.
-   **Log** temperature, salinity, and turbidity if equipped with sensors to record these variables in-situ
-   **Log current speed and direction at the seabed**: this is particularly important in the deep sea as it governs bait plume size and detection radius, and is the main reason deep-sea MaxN is hard to compare across sites.
-   Log evidence of anthropogenic impact (trawl scars, litter, sediment plumes), and any litter items observed — these are increasingly required for impact baselines.

## 7.5 Data Sharing Pathways 

-   **Also see previous section on ROV, AUV, towed cameras.**
-   **OBIS and GBIF:** Use the **OBIS-ENV-DATA** structure: Event core + Occurrence extension + extended MeasurementOrFact (eMoF). eMoF lets you attach measurements to both events (gear type, soak time, temperature) and occurrences (length, weight). OBIS explicitly recommends putting all quantitative measurements and sampling facts in eMoF rather than in the Darwin Core files themselves. Put MaxN, soak time, bait mass and bait type there as eMoF terms with BODC NERC vocabulary IDs. [Dimevil](https://dimevil.github.io/croment/23-create-schema/index.html)[Obis](https://manual.obis.org/darwin_core.html) Deep-sea records are valuable here because coverage is so sparse.
-   Contribute through your national OBIS node, and flag the dataset to **Challenger 150** and the **Deep Ocean Observing Strategy (DOOS)** so it's counted in deep-sea EOV assessments.
-   **FathomNet** for annotated frames intended as AI training data, this is the main community resource for deep-sea machine learning, and your annotations become far more reusable there.
-   **Squidle+** for annotated imagery with a persistent annotation model; **PANGAEA** for imagery plus sensor data with a DOI; **Ocean Networks Canada** and **NOAA NCEI** if you're working through those programmes.
-   **GlobalArchive** still works for the fish annotation tables if you used EventMeasure, the method is user-definable, so a deep-sea lander campaign can be registered as its own method with its own sample/OpCode structure. [Brooke Gibbons](https://globalarchivemanual.github.io/definitions)
-   If you're working in an ISA contract area or in ABNJ, note that **ISA DeepData** submission may be a contractual obligation, and it is *in addition to*, not instead of, OBIS.
-   Deposit your own written SOP in the **Ocean Best Practices System (OBPS)** so it gets a DOI and others can cite the exact version you used. Vehicle design in a repository with a DOI if it's novel, deep-sea lander designs are under-documented.

## 7.6 Additional Considerations

-   **Be honest about what MaxN is.** It’s a conservative relative abundance index over an unknown and variable bait-plume area, not density. It saturates for schooling species and is sensitive to visibility and current.
-   **Generalise coordinates for fishery-sensitive taxa** e.g., aggregating sharks, grouper spawning sites rather than withholding the whole dataset.
-   **Leave as little behind as possible.** Use non-toxic ballast (avoid lead), minimise expendables, and record what was left on the seabed and where. Report any gear loss.
-   **Light and bait are disturbances.** Repeated deployments at the same site can condition scavenger communities, and lights may deter some taxa entirely.

**Guidance needed:** Applicable ethics approvals and permitting requirements for baited camera deployments in ABNJ.
{ .contribution-prompt }

[:lucide-file-pen-line: Contribute additional guidance →](https://github.com/bbnj-observation-toolkit/bbnj-observation-toolkit.github.io/issues/new?template=1-content-update.yml){ .contribution-button .expand }
