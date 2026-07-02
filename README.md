# Automated ETL Pipeline: Semi-Structured Metadata Parsing

## Project Overview
This project features a custom Python-based ETL (Extract, Transform, Load) pipeline designed to ingest, parse, and normalize semi-structured flat-file text datasets. Using object metadata from an Amazon product dataset, the script dynamically tokenizes, filters, and restructures raw, multi-layered text records into optimized relational SQL database schemas.

In fields like bioinformatics, processing non-standardized text blocks (such as genomic flat-files, FASTA, or clinical data) is a core bottleneck. This project demonstrates the programmatic logic required to handle complex text streams and enforce data integration.

## Features
- **Custom Flat-File Stream Parsing:** Sequentially scans raw text blocks, identifying distinct structural headers (`Id:`, `similar:`, `categories:`, `reviews:`) to dynamically split records.
- **Data Integrity & Validation:** Automatically catches and excludes invalid, empty, or discontinued product entries.
- **Relational Mapping:** Maps nested metadata into relational structures by isolating distinct objects (Products, Target Similarities, Categories, and User Reviews) and formatting data into valid SQL `INSERT` operations.
- **Modular Architecture:** Built using clean, functional engineering patterns to separate data extraction, type conversion, and formatting logic.

## Technical Stack
- **Language:** Python 3.x
- **Concepts:** ETL Pipelines, String Tokenization, Functional Programming, Relational Database Normalization, SQL Generation

## File Structure
- `Amazon.py`: The core Python script containing the parsing logic, dictionary mappings, and data execution block.
- `amazon-meta.txt`: The source raw text data file containing the semi-structured metadata blocks (not included in repo if file size is too large).

## Future Scope / Domain Adaptation
The core text-parsing and token-mapping frameworks implemented in `Amazon.py` are highly adaptable. The modular design allows it to be easily retooled to parse massive, public biological flat-file databases (such as NCBI, Ensembl, or UniProt) into structured SQL databases for downstream analytical pipelines.
