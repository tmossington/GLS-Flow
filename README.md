# GLS-Flow
A Python-based scientific workflow for the collection and analysis of Sentinel satellite data to monitor environmental conditions in the Great Lakes.

The goal of GLS-Flow is to build a complete data pipeline for monitoring the Great Lakes ecosystem. I wanted to create a workflow that can automatically find the right satellite data, process it into a usable format, and then analyze it for key environmental signs like algae blooms, water turbidity, and ice buildup.

## Workflow Plan

The project is broken down into four main parts:

1. **`[In Progress]` Module 1: Data Ingestor**
   *  Handles authenthicating with the CDSE API.
   *  Searches for data based on location, date, and sensor type.
   *  Downloads raw satellite files.

2. **`[Planned]` Module 2: Pre-processing**
   * Runs processing graphs using the SNAP framework.
   * Corrects the raw data depending on which Satellite the data is collected from (Sentinel-1, Sentintel-2, Sentinel-3).
   * Crops the data to the area of interest and saves it in an analysis ready format.
  
3. **`[Planned]` Module 3: Analysis**
   * Runs algorithms for a variety of environmental analyses (Algae buildup, ice cover, etc.)
  
4. **`[Planned]` Module 4: Visualizations**
   * Plots for visualizing results.
