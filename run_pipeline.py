import subprocess
import sys
import time

PIPELINE = [
    ("Dataset Validation", ["python", "ingestion/validate_datasets.py"]),
    ("Extract", ["python", "etl/extract.py"]),
    ("Clean", ["python", "etl/clean.py"]),
    ("Load Processed Data", ["python", "etl/load.py"]),
    ("Load Dimensions", ["python", "-m", "warehouse.load_dimensions"]),
    ("Load Fact Table", ["python", "-m", "warehouse.load_fact"]),
    ("Create Analytics Views", ["python", "-m", "analytics.create_views"]),
    ("Spark Revenue Analytics", ["python", "-m", "spark_jobs.revenue_job"]),
    ("Generate Quality Report", ["python", "reports/pipeline_report.py"]),
]

print("=" * 80)
print(" Cloud Optimized Big Data Hub Pipeline ")
print("=" * 80)

start = time.time()

for name, command in PIPELINE:

    print(f"\nRunning: {name}")
    print("-" * 80)

    result = subprocess.run(command)

    if result.returncode != 0:
        print(f"\nPipeline stopped at: {name}")
        sys.exit(1)

    print(f"{name} Completed Successfully")

end = time.time()

print("Pipeline Completed Successfully")
print(f"Total Time : {round(end - start, 2)} seconds")