# Ethics Reflection

## Why is it important to verify data collected from public APIs?

Public API data should be verified because public availability does not automatically guarantee accuracy, completeness, or currentness. API responses can contain missing fields, changed values, archived repositories, forks, or other records that require interpretation. Verification helps confirm that the fields used in the analysis mean what the analyst assumes they mean and reduces the risk of drawing conclusions from stale or malformed data.

## Why should data analysts document the source of their data?

Documentation provides traceability and reproducibility. A reviewer should be able to understand where the data came from, what endpoint or source was used, when it was collected, what filters were applied, and how the data was transformed. In this project, the GitHub Search API is the intended primary source, and the collector script records the endpoint, query, and transformation logic.

## How can missing or inaccurate data affect data analysis and decision-making?

Missing values can reduce the reliability of averages, counts, comparisons, and grouped summaries. Inaccurate values can create false rankings or trends and may lead decision-makers to prioritize the wrong projects. A responsible analyst should identify missing data, use a transparent treatment, and explain limitations rather than silently replacing values in a way that changes the meaning of the dataset.

## Responsible practice used in this project

The project extracts only required nested fields, removes duplicate repository records using owner and repository name, preserves meaningful missing values, converts date fields into usable date values, and keeps the collection logic in a separate Python script. The analysis should be refreshed before making real-world decisions because GitHub metrics are dynamic.
