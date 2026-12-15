import sys

from pyspark import SparkContext, SparkConf
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

from pathlib import Path
from timeit import default_timer as timer

conf = SparkConf().setAppName("DarshanTraces").set("spark.port.maxRetries", "100")
sc = SparkContext(conf = conf)
spark = SparkSession(sc)

def main():
    # Check if command is correct
    argc = len(sys.argv)

    if (argc < 3):
        print(f"Usage: submit-spark --master yarn darshan.py <arg1> <arg2> <argN> <output_path>")
        exit(1)

    # Retrieve all arguments
    TRACES_PATH = Path(sys.argv[1])
    OUTPUT_PATH = Path(sys.argv[argc-1])
    JOBS = []
    for i in range(1, argc-1):
        JOBS.append(sys.argv[i])


    start = timer()

    # TODO: Le travail

    end = timer()
    print(f"{end - start} seconds")

if __name__ == "__main__":
    main()