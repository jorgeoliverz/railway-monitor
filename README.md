# Railway Performance Monitor

## 1. Project Overview

Railway Performance Monitor is an end-to-end Data Engineering project focused on monitoring and analyzing the performance of Renfe Cercanías services across Spain using publicly available railway data.

The project implements a Medallion Architecture to ingest, store, transform, validate, and analyze railway data, ultimately delivering an interactive geospatial monitoring application.

The application will provide a map-based interface to explore railway networks, train positions, service delays, stations, and operational alerts.

## 2. Project Objectives

- Build an end-to-end data pipeline using real-world public data.
- Implement a Medallion Architecture with Bronze, Silver, and Gold layers.
- Integrate static and real-time GTFS datasets.
- Maintain historical records of railway operations.
- Implement data quality and validation mechanisms.
- Develop an analytical data model optimized for reporting.
- Calculate railway performance indicators.
- Build an interactive geospatial railway monitoring application.
- Ensure project reproducibility and maintainability.

## 3. Project Scope

The initial scope is limited to Renfe Cercanías services in Spain.

The Minimum Viable Product (MVP) will focus on:

- Train positions.
- Scheduled railway services.
- Reported and predicted delays.
- Railway stations and routes.
- Service alerts.
- Historical performance analysis.
- Geospatial visualization.

Additional railway operators and external data providers may be incorporated in future versions.

## 4. Data Sources

### Renfe Open Data

Renfe Open Data is the primary data provider for the project.

### Real-Time GTFS Data

| Dataset | Endpoint |
|---|---|
| Trip Updates | https://gtfsrt.renfe.com/trip_updates.json |
| Vehicle Positions | https://gtfsrt.renfe.com/vehicle_positions.json |
| Service Alerts | https://gtfsrt.renfe.com/alerts.json |

These endpoints provide operational information about railway services, train locations, delays, and service disruptions.

### Static GTFS Data

The static GTFS dataset provides reference information about the railway network and scheduled services.

| File | Description |
|---|---|
| agency.txt | Transport agencies |
| calendar.txt | Service calendars |
| routes.txt | Railway routes |
| shapes.txt | Geographic route geometries |
| stop_times.txt | Scheduled arrival and departure times |
| stops.txt | Railway stations and stops |
| transfers.txt | Transfer information |
| trips.txt | Scheduled trips |

The static dataset will also support the geographic representation of railway stations and routes.

## 5. Initial Data Discovery and Validation

An initial exploratory analysis was conducted to evaluate the compatibility between the static and real-time GTFS datasets.

The following relationships were successfully validated using sample records:

| Relationship | Status |
|---|---|
| Trip Updates → Trips | Validated |
| Vehicle Positions → Trips | Validated |
| Trips → Routes | Validated |
| Trip Updates → Stops | Validated |
| Vehicle Positions → Stops | Validated |
| Service Alerts → Stops | Validated |
| Trip Updates → Stop Times | Validated |
| Trips → Calendar | Validated |

All eight sample-level integration checks were successful.

These results demonstrate the feasibility of integrating the datasets. However, comprehensive referential integrity and coverage validation will be implemented during pipeline development.

## 6. Data Architecture

The project follows a Medallion Architecture, separating raw data ingestion, data transformation, and analytical processing.

```text
              RENFE OPEN DATA
                     |
          +----------+----------+
          |                     |
      Static GTFS          Real-Time GTFS
          |                     |
          +----------+----------+
                     |
                     v
              BRONZE LAYER
              Raw JSON / ZIP
                     |
                     v
              SILVER LAYER
           Cleaned Parquet Data
                     |
                     v
               GOLD LAYER
          DuckDB Analytical Model
                     |
                     v
         GEOSPATIAL APPLICATION
           Interactive Railway Map
```

### Bronze Layer

Responsible for ingesting and preserving source data in its original format.

- Raw JSON responses.
- Original GTFS ZIP archives.
- UTC extraction timestamps.
- Historical snapshots.
- Source data traceability.

### Silver Layer

Responsible for transforming raw data into structured, validated, and standardized datasets.

- Data cleaning.
- Schema normalization.
- Data type standardization.
- Deduplication.
- Referential integrity validation.
- Static and real-time data integration.
- Partitioned Parquet storage.

### Gold Layer

Responsible for delivering analytics-ready datasets and performance indicators.

- DuckDB analytical database.
- Dimensional data modeling.
- Fact and dimension tables.
- SQL transformations.
- Aggregated performance metrics.
- Geospatial analytical datasets.

### Application Layer

Responsible for presenting railway information through an interactive geospatial interface.

The application will consume analytical datasets from the Gold layer without directly accessing raw source APIs.

## 7. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Pipeline development |
| Conda | Environment management |
| pip | Python dependency management |
| Requests | HTTP data ingestion |
| Pandas | Data transformation |
| Apache Parquet | Columnar data storage |
| PyArrow | Parquet processing |
| DuckDB | Analytical database and SQL processing |
| SQL | Analytical transformations |
| Streamlit | Interactive application development |
| Plotly | Interactive data visualization |
| Pytest | Automated testing |
| Git | Version control |
| GitHub | Source code repository |
| Visual Studio Code | Development environment |
| Docker | Application containerization |
| Docker Compose | Multi-container service orchestration |

Additional geospatial visualization libraries, such as PyDeck or Folium, may be evaluated during application development.

## 8. Data Ingestion Strategy

The pipeline will initially follow a scheduled batch ingestion approach.

| Data Source | Proposed Frequency |
|---|---|
| Trip Updates | Every 5 minutes |
| Vehicle Positions | Every 5 minutes |
| Service Alerts | Every 5 minutes |
| Static GTFS | Daily |

Real-time feeds will be collected periodically to build historical operational datasets.

The proposed ingestion frequency represents approximately 864 daily requests across the three real-time endpoints, excluding static dataset requests and retries.

The ingestion process will prioritize:

- Historical data preservation.
- Incremental ingestion.
- Append-only raw snapshots.
- UTC extraction timestamps.
- Static dataset version tracking.
- Error handling and logging.
- Reproducible processing.

The ingestion frequency may be adjusted depending on API availability, update frequency, and usage restrictions.

## 9. Data Integration Strategy

Static and real-time datasets will be integrated using GTFS identifiers.

| Integration Key | Purpose |
|---|---|
| trip_id | Identify scheduled railway trips |
| route_id | Associate trips with railway routes |
| stop_id | Identify railway stations |
| service_id | Associate trips with service calendars |
| shape_id | Associate trips with geographic route geometries |
| stop_sequence | Identify ordered stops within trips |

Identifiers will be preserved as strings to prevent the loss of leading zeros and maintain source consistency.

Service dates, extraction timestamps, stop sequences, and static dataset versions will be considered when integrating historical observations.

Repeated observations of the same train or trip will not automatically be treated as independent railway services.

## 10. Analytical Data Model

The Gold layer will follow a dimensional modeling approach optimized for analytical queries.

Potential dimension tables include:

- dim_date
- dim_time
- dim_station
- dim_route
- dim_trip
- dim_service

Potential fact tables include:

- fact_trip_updates
- fact_vehicle_positions
- fact_service_alerts

The final analytical model, table grain, and primary keys will be defined after completing the Silver layer and evaluating the available data.

## 11. Key Performance Indicators

The analytical layer will support the calculation of railway performance indicators.

Potential KPIs include:

- Average reported delay.
- Median reported delay.
- Maximum reported delay.
- Delay distribution.
- Percentage of observed trips exceeding a delay threshold.
- Active observed trains.
- Active service alerts.
- Delays by railway route.
- Delays by station.
- Delays by time of day.
- Historical delay trends.
- Performance comparison between railway networks.

Reported and predicted delays will be distinguished from confirmed operational delays whenever the available data allows.

Cancellation and punctuality metrics will only be implemented if the source data provides sufficient evidence to calculate them reliably.

## 12. Geospatial Railway Monitoring Application

The final product will be an interactive railway monitoring application centered around a geographic map of Spain.

Rather than relying exclusively on traditional dashboard visualizations, the application will combine geographic exploration with railway performance analytics.

### Planned Features

- Interactive map of Spain.
- Geographic representation of Cercanías networks.
- Railway station locations.
- Railway route geometries.
- Latest available train positions.
- Color-coded delay indicators.
- Service alert visualization.
- Railway network and route filters.
- Station-level information.
- Historical performance charts.
- Operational KPI summaries.
- Data freshness indicators.

### Geographic Data Sources

| Dataset | Geographic Information |
|---|---|
| Vehicle Positions | Train latitude and longitude |
| stops.txt | Station coordinates |
| shapes.txt | Railway route geometries |
| routes.txt | Railway route information |
| Trip Updates | Reported delays associated with trips and stops |
| Service Alerts | Alerts associated with affected entities |

The application will initially be developed using Streamlit and Plotly.

The final interface design and mapping technology will be evaluated during the application development phase.

## 13. Data Quality and Validation

Data quality checks will be implemented throughout the pipeline.

Planned validation mechanisms include:

- Schema validation.
- Missing value detection.
- Duplicate detection.
- Referential integrity checks.
- Identifier consistency.
- Timestamp validation.
- Service date validation.
- Geographic coordinate validation.
- Data freshness monitoring.
- Source availability monitoring.

GTFS-specific characteristics, including scheduled times exceeding 24:00:00 and service dates crossing midnight, will be considered during data transformation.

## 14. Project Structure

```text
railway-monitor/
├── data/
│   ├── bronze/
│   ├── silver/
│   └── gold/
├── src/
│   ├── ingestion/
│   ├── transformations/
│   └── analytics/
├── app/
├── config/
├── tests/
├── .gitignore
├── requirements.txt
└── README.md
```

| Directory | Responsibility |
|---|---|
| data/bronze/ | Raw source data |
| data/silver/ | Cleaned and standardized datasets |
| data/gold/ | Analytical database and datasets |
| src/ingestion/ | Data ingestion logic |
| src/transformations/ | Data transformation and validation |
| src/analytics/ | Analytical processing and SQL |
| app/ | Geospatial monitoring application |
| config/ | Pipeline configuration |
| tests/ | Automated tests |

The internal structure of each directory will evolve as the corresponding pipeline components are implemented.

## 15. Development Environment

The project uses an isolated Conda environment running Python 3.12.

The development environment can be created using:

```bash
conda create --name railway-monitor python=3.12
```

Activate the environment:

```bash
conda activate railway-monitor
```

Install the dependencies recorded in the project:

```bash
python -m pip install -r requirements.txt
```

### Dependency Management

Conda is responsible for managing the isolated environment and Python version.

Python application dependencies are managed through pip and documented in requirements.txt.

Dependencies will be introduced progressively as each pipeline component is developed and tested.

Tested dependency versions will be recorded to improve reproducibility.

The project is currently being developed using Python 3.12.16.

## 16. Version Control and Data Storage

Git and GitHub are used to manage the project source code and documentation.

Generated datasets, local analytical databases, temporary files, and environment-specific artifacts will be excluded from version control through .gitignore.

The repository will prioritize reproducible source code rather than storing large volumes of generated railway data.

## 17. Project Roadmap

| Phase | Description | Status |
|---|---|---|
| 01 | Project Definition | Completed |
| 02 | Initial Data Discovery and Validation | Completed |
| 03 | Architecture and Documentation | Completed |
| 04 | Project Setup | In Progress |
| 05 | Bronze Layer Implementation | Pending |
| 06 | Silver Layer Implementation | Pending |
| 07 | Gold Layer Implementation | Pending |
| 08 | Geospatial Application Development | Pending |
| 09 | Testing and Data Quality | Pending |
| 10 | Docker Containerization | Pending |
| 11 | Final Documentation and Deployment | Pending |

### Project Setup Progress

- [x] Local project directory
- [x] Git repository verification
- [x] Conda environment creation
- [x] Python interpreter configuration
- [x] Project directory structure
- [x] Dependency management
- [x] Git ignore configuration
- [ ] Initial project setup commit

## 18. Known Limitations

- Historical real-time data will only be available from the beginning of the ingestion process.
- Real-time data availability depends on Renfe's public APIs.
- API rate limits and availability guarantees have not yet been confirmed.
- Periodic snapshots may not capture every operational event.
- Reported delays may represent predictions rather than confirmed arrival or departure delays.
- Static GTFS datasets may change over time.
- Geographic coverage depends on the available source datasets.
- Railway network classification may require additional mapping and validation.
- Initial integration checks are sample-based and do not guarantee complete dataset consistency.

## 19. Future Improvements

Potential future enhancements include:

- Automated pipeline orchestration.
- Cloud-based data storage.
- Continuous integration and automated testing.
- Additional railway data providers.
- Near-real-time processing.
- Advanced geospatial analytics.
- Historical train movement visualization.
- Delay prediction models.
- Automated data quality reporting.

## 20. Project Status

**Currently under development.**

The project definition, initial data discovery, architecture design, development environment, and directory structure have been completed.

The current focus is establishing a reproducible development environment and preparing the project for Bronze layer implementation.