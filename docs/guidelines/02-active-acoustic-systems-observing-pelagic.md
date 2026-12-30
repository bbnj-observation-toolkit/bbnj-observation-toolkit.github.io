# 2. Active Acoustic Systems: Observing Pelagic Communities

*Contributing Authors: Rogers, A., and Von Krusenstiern, K.*

**Keywords:** Nekton, Micronekton, Deep Scattering Layer (DSL), Seamounts, Fronts, Warm/Cold Core Rings

## 2.1 Overview

Biological acoustics are based on detection of marine organisms which have a different density to that of seawater. Because different groups of animals have different sound reflection properties, biological acoustics can discriminate different types of organisms, and, if target strength is known, used to estimate abundance. Biological acoustics data are therefore important in estimates of abundance of fisheries species for purposes of management, but can also be an important tool in studying the behaviour of pelagic organisms (e.g. the Deep Scattering Layer or DSL). Such echosounders have been conventionally mounted on the hulls of ships, but more recently are deployed on autonomous platforms including AUVs, ASVs, gliders and moorings.

## 2.2 BBNJ Relevance

Active acoustic systems can provide vital information on pelagic biodiversity in areas beyond national jurisdiction. By detecting the distribution, abundance and vertical movements of fish, zooplankton and other organisms, they can help identify ecologically important areas, inform area-based management and environmental impact assessments, and track changes over time. These observations help fill major knowledge gaps in the open ocean and support evidence-based, precautionary implementation of the BBNJ Agreement.

## 2.3 Common Observations/Technologies

The most commonly used biological echosounder is the Kongsberg EK80 system. Documentation for this system can be accessed on [their website](https://www.kongsbergdiscovery.net/ek80/documents.htm). EK80s generate “raw” datafiles which should be coupled with data from a motion sensor unit which measures heading, pitch, and roll. “.bot” files record the bottom reflection data. “.xyz” files are position related. Transducer platform metadata are also recorded. The Echoview software package is used to process the data. The User has to select whether single, multiple or wideband frequencies are used in surveys, which depends in turn on what organisms are being detected.

**Guidance needed:** Fisheries acoustics methods and technologies.
{ .contribution-prompt }

[:lucide-file-pen-line: Contribute additional guidance →](https://github.com/bbnj-observation-toolkit/bbnj-observation-toolkit.github.io/issues/new?template=1-content-update.yml){ .contribution-button .expand }

## 2.4 Community Standards

Surveys should be designed both spatially and temporally to collect data on the organisms of most interest. For example, the DSL remains at depth during the day but migrates to the surface and disperse at dusk / early evening and aggregate and migrate from the surface to depth at daybreak. Movement from the surface to depth is a driver of interaction between the DSL and seafloor at seamounts (topographic blockage) and a time of maximum feeding activity of seamount associated predators preying on micronekton making up the DSL.

**Guidance needed:** Types of split-beam sonar surveys, including dedicated surveys targeting pelagic organisms and scattering layers, seep detection, and opportunistic data collection through ping synchronization with other acoustic systems (e.g., MBES) as part of the Map the Gap approach.
{ .contribution-prompt }

[:lucide-file-pen-line: Contribute additional guidance →](https://github.com/bbnj-observation-toolkit/bbnj-observation-toolkit.github.io/issues/new?template=1-content-update.yml){ .contribution-button .expand }

Sound transmission in seawater depends on its physical properties. It is therefore critical that such echosounders are calibrated in the waters in which they are to be deployed following the manufacturer’s recommendations, calibration equipment and by a trained personnel. There are a number of useful reference sources for the planning and execution of acoustic surveys including:

-   ICES (2025) [Manual for International Pelagic Surveys, coordinated by ICES Working Group of International Pelagic Surveys](https://doi.org/10.17895/ices.pub.28269671).

-   Fielding, S. (2018) [Report of acoustic processing routines & quality checking methods](http://dx.doi.org/10.25607/OBP-442).

-   Demer, D.A., et al. (2015) [Calibration of acoustic instruments](https://doi.org/10.17895/ices.pub.5494). ICES Cooperative Research Report No. 326

## 2.5 Data Sharing Pathways

There is no globally accepted database for EK80 or other biological echosounder data. In the US some EK80 data are archived in the [NOAA National Centres for Environmental Information (NCEI) database](https://www.ncei.noaa.gov/). The [Ocean Data Platform](https://www.hubocean.earth/) hosted by HUB Ocean also contains extensive EK80 datasets. Many individual scientific institutions retain EK80 data for regions where they undertake their science.

## 2.6 Additional Considerations

Other systems on ships can interfere with biological echosounders which means that some systems may have to be switched off during surveys. It is possible to synchronise biological echosounders with other Kongsberg / Simrad active acoustic systems but this generally requires a high level of technical expertise to achieve. Bubble entrainment under the hull and therefore transducers of ships or other platforms can be a significant issue, particularly above certain speeds or in rough weather.
