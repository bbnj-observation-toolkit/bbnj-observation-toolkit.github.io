# 1. Seafloor Echosounders & Sonars: Seabed Mapping

*Contributing Authors: Von Krusenstiern, K., and Wright, D.*

**Keywords:** Seabed 2030, seafloor habitat

## 1.1 Overview

While there are many ways to conduct seabed mapping, this section focuses on a commonly utilized set of acoustic sonars, including Multibeam Echosounder (MBES), sidescan sonars (SSS), Synthetic Aperture Sonar (SAS), and Sub-Bottom Profilers. At the basic level, these sonars emit a sound pulse (ping) and then listen to the echo. Combined with a known speed of sound through the water column, the amount of time it takes the ping to hit the bottom and the echo to return informs us of the distance to the bottom. When the sonar is deployed, a map of the seafloor can be built from the series of pings. Additionally, the intensity of the return echo (‘backscatter’) can inform the substrate type.

## 1.2 Relevance to BBNJ

Seabed mapping is a critical first step for surveying the ABNJ to identify and home in on areas of interest which link to each of the pillars of the BBNJ Agreement. Describing the bathymetry and relief of the seafloor is essential to understanding the different features, habitats and the ecosystems that they host. Biodiversity management requires fundamental information about habitat types and, when maps are combined with biological observations, environmental data and oceanography, they can help identify candidate areas for ABMTs including MPAs - one of the BBNJ Agreements principal pillars ([Evans et al 2015](https://doi.org/10.1093/icesjms/fsv012); [Howell et al., 2016](https://doi.org/10.1016/j.dsr.2016.07.005)). Seabed information also helps establish environmental baseline against which impacts can be assessed. Bathymetry provides a base layer onto which biological characterisation elements and predictions can be integrated. Mapping can also enable more targeted scientific expeditions, helping to locate areas which are most likely to harbour novel genetic diversity - thereby linking to the MGR element of BBNJ. Finally, capacity building and technology transfer in terms of mapping technology and expertise can strengthen a countries’ ability to participate meaningfully in BBNJ implementation.

## 1.3 Common Observations/Technologies

-   **Single-beam sonar (SBES) :** sends a single beam of sound straight down to get a single depth reading at a time. Nearly every vessel will have some version of a single-beam sonar. The generated dataset will be soundings in a straight line.

-   **Multibeam Echosounder (MBES):** sends out a fan of many beams (often from the hull of a vessel), simultaneously covering a wide swath of seafloor with each ping. Using a ‘mowing the lawn’ pattern, where each survey line builds upon the previous, a detailed map of the seafloor can be created. In creating a map of the seafloor, a MBES can produce both bathymetry and backscatter from the same acoustic pulse. Bathymetry (depth) is computed by measuring the exact two-way-travel-time of an acoustic pulse as it leaves the MBES, bounces off the seafloor, and returns to the receiver array of the MBES. Backscatter (reflectivity/intensity) is computed by measuring, not the travel-time, but the strength of the returned sound signal. Harder surfaces, such as lava flows or corals, will reflect more energy and thus produce a stronger backscatter signal; whereas softer surfaces, such as sediments, will absorb or scatter more energy, thus yielding a weaker return. Backscatter data can thus be leveraged for mapping seafloor substrate and identifying features such as shipwrecks, rock outcrops, and/or other pronounced seafloor features on the seafloor The fan-shaped beams from some MBES are useful for time-series acoustic backscatter through the entire water column as well, making them ideal for 3D mapping of schools of fish, gas seeps, or other water-column structures. This is to be differentiated from *optical* backscattering sensors and fluorometers that measure the scattering of light at specific angles to quantify suspended sediment transport, chlorophyll, or turbidity in the water column.

-   **Sidescan Sonar:** Like an MBES, a sidescan sonar measures the reflectivity/intensity of an acoustic signal but does so in a different configuration (position-wise) and with the resulting data processed differently as well. A sidescan sonar is often configured as an instrument towed behind a ship, and often much closer to the seafloor. Hence, the acoustic pulses hit the seafloor at a very flat “grazing angle,” creating sharper contrasts and longer shadows behind geological formations, shipwrecks, or other structures. And because a standard sidescan sonar does not measure true water depth across its swath, as an MBES does, processing software must use geometric math to estimate where the returning echos have hit the seafloor (i.e., where each pixel in the backscatter image is geographically located).

-   **Synthetic Aperture Sonar (SAS):** Like a sidescan sonar, a SAS looks out to the sides to build an image of the seafloor. However, the method of building this image differs. In sidescan, the length of the receiver array sets the resolution, the resolution increases with distance as the sound travels further from the instrument. Conversely, a SAS combines overlapping pings as the sonar moves forward in distance and uses processing algorithms to “synthesize” a much longer array than what is built physically. As a result, the imagery has a higher resolution that stays the same across the entire swath. SAS requires accurate position and motion and is commonly deployed on AUVs. Building the bigger picture, where an MBES gives the shape of the seafloor and sidescan gives a picture of it, SAS gives a more thorough and detailed picture.

-   **Sub Bottom Profiler (SBP)**: Whereas an MBES, SSS, and SAS measure properties of the seafloor surface, a Sub-Bottom Profiler looks beneath it. The sonar sends a lower frequency ping straight down and some of that energy passes through the seafloor into the sediment layers below. Each time the pulse crosses a boundary between materials with different properties (for example a sediment layer over bedrock), part of this energy is reflected back to the sonar. The returns then create a two-dimensional cross-section of the layers along the vessel’s track. How deep the SBP goes depends on the sonar frequency, power, sediment type, and ocean environmental conditions. A sub-bottom profiler is different from marine seismic systems (not discussed here), which use higher power and lower frequency sonars to image hundreds to thousands of meters below the seafloor.

These sonars can be deployed on vessels (hull, over-the-side), autonomous vehicles such as Autonomous Underwater Vehicles (AUV) and Autonomous Surface Vehicles (ASV), Remote Operated Vehicles (ROV) and/or Human Occupied Vehicles (HOV), and in the case of sidescan sonars, as tow-bodies.

## 1.4 Community Guidelines

Sidescan Sonar, Multibeam Echosounder, Synthetic Aperture Sonar, and Sub Bottom Profiler data are collected with manufacturer specific and/or commercially available software (i.e: Qinsy, Navi, HyPack) that couples the acoustic returns with high resolution motion and position data. These software(s) generate raw data files that can be stitched together in a relevant post-processing software. Generally, manufacturer specific softwares and/or commercially available softwares are an additional license cost in addition to the sonar hardware.

Raw data are processed into data formats useful for further scientific analysis using commercially available and/or open-source software (Qimera, Caris, MB-Systems, SonarWiz). The right software depends on the end objectives of the data.

There are a variety of community created guidelines for acquiring and processing SSS, MBES, SAS, and/or SBP data. Descriptions can be found at the following websites

-   [Ocean Mapping Wiki](https://github.com/oceanmapping/community/wiki)

-   [Ocean Best Practices](https://oceanbestpractices.org/)

-   [General Bathymetric Chart of the Oceans (GEBCO) Guidelines](https://www.gebco.net/about-us/committees-groups/tscom)

-   [GEBCO transit guidelines](https://www.gebco.net/news/gebco-guidance-multibeam-transit-mapping-document)

-   [GEOHAB (Marine Geological and Biological Habitat Mapping) Backscatter Working Group](https://geohab.org/backscatter-working-group/) Guidelines and Recommendations

-   [AusSeabed MUltibeam Guidelines](https://www.ausseabed.gov.au/resources/publications/Multibeam-Guidelines_v2.pdf)

-   [AusSeabed Sub-bottom Profiling Guidelines](https://ecat.ga.gov.au/geonetwork/srv/api/records/4c1f7f58-3987-4b60-a3bb-c391dcea00bf)

Common practice is to document survey objectives, survey type, acquisition settings, and survey geodetics during all acoustic surveys during a research cruise. A thorough report also includes information about ancillary equipment to acquisition including position sensors, motion sensors, sound velocity sensors, and sound velocity profiling equipment. Geodetics reporting includes defining horizontal and vertical datums of acquisition. This information is useful for future organizations and/or parties using the data.

## 1.5 Data Sharing Pathways

While there are many ways to process and store raw and derived sea-mapping data products, the ultimate goal should be the integration of these data into the global GEBCO repository. 

**Guidance needed:** Common data sharing pathways for raw, processed, and gridded data, including the roles of MGDS, NCEI, GMRT, GEBCO, and EMODnet.
{ .contribution-prompt }

[:lucide-file-pen-line: Contribute additional guidance →](https://github.com/bbnj-observation-toolkit/bbnj-observation-toolkit.github.io/issues/new?template=1-content-update.yml){ .contribution-button .expand }

## 1.6 Additional Considerations

**Guidance needed:** Sound velocity profiles, instrument calibration (MBES → MAC), ping synchronization, and frequency-dependent considerations.
{ .contribution-prompt }

[:lucide-file-plus: Contribute missing content →](https://github.com/bbnj-observation-toolkit/bbnj-observation-toolkit.github.io/issues/new?template=2-missing-content.yml){ .contribution-button .missing }


