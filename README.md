# SWYNEX – Containerize Demo

## Project Overview
This project demonstrates a Docker-based container for processing a synthetic delivery pipeline dataset.

## Tools Used
- Python 3.12
- Docker
- CSV
- GitHub

## Input Dataset
File: `data/practice-data.csv`

- Total records: 24
- Total fields: 5
- All records are synthetic practice data.

## Fields
- `run_id`: Synthetic run identifier (text).
- `stage`: Pipeline stage.
- `status`: Pipeline status.
- `duration_seconds`: Duration in seconds (integer).
- `version`: Version label (text).

## Container Features
- Uses Python 3.12 slim image.
- Runs as a non-root user named `appuser`.
- Reads input and output paths from environment variables.
- Validates required fields and duration values.
- Saves processed records to a CSV output file.

## Build and Run

Build the image:

    docker build -t swynex-container-demo .

Run the container:

    docker run --rm --env-file .env.example -v "$(pwd)/output:/app/output" swynex-container-demo

## Validation
Three validation cases are required:

1. Normal input – process all 24 records.
2. Missing or empty input – application should report an error.
3. Constraint violation – negative duration should be rejected.

Actual observed results and evidence will be recorded after running the tests in `validation-template.csv`.

## Assumptions
- The supplied practice dataset is synthetic.
- `duration_seconds` must be a non-negative integer.
- `run_id` and `version` are preserved as text.
- Missing required values are rejected, not silently replaced.

## Limitations
- This is a local demonstration only.
- No production systems or real customer data are used.
- The application processes CSV files only.
- Docker must be installed to build and run the container.
