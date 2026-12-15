import sys

from pyspark import SparkContext, SparkConf
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

from timeit import default_timer as timer

def main():
    argc = len(sys.argv)

    if (argc < 3):
        print(f"Usage: submit-spark --master yarn darshan.py <arg1> <arg2> <argN> <output_path>")
        exit(1)

    start = timer()

    # TODO: Le travail

    end = timer()
    print(f"{end - start} seconds")

    return 

if __name__ == "__main__":
    main()