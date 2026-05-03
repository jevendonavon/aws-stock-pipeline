import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from awsgluedq.transforms import EvaluateDataQuality

args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Default ruleset used by all target nodes with data quality enabled
DEFAULT_DATA_QUALITY_RULESET = """
    Rules = [
        ColumnCount > 0
    ]
"""

# Script generated for node AWS Glue Data Catalog
AWSGlueDataCatalog_node1777782631474 = glueContext.create_dynamic_frame.from_catalog(database="stock_database", table_name="raw", transformation_ctx="AWSGlueDataCatalog_node1777782631474")

# Script generated for node Change Schema
ChangeSchema_node1777782895329 = ApplyMapping.apply(frame=AWSGlueDataCatalog_node1777782631474, mappings=[("col0", "string", "date", "string"), ("col1", "double", "open_price", "double"), ("col2", "double", "high_price", "double"), ("col3", "double", "low_price", "double"), ("col4", "double", "close_price", "double"), ("col5", "long", "volume", "long"), ("col6", "string", "ticker", "string"), ("col7", "double", "daily_return", "double"), ("col8", "double", "ma_7", "double")], transformation_ctx="ChangeSchema_node1777782895329")

# Script generated for node Amazon S3
EvaluateDataQuality().process_rows(frame=ChangeSchema_node1777782895329, ruleset=DEFAULT_DATA_QUALITY_RULESET, publishing_options={"dataQualityEvaluationContext": "EvaluateDataQuality_node1777782383763", "enableDataQualityResultsPublishing": True}, additional_options={"dataQualityResultsPublishing.strategy": "BEST_EFFORT", "observations.scope": "ALL"})
AmazonS3_node1777797115910 = glueContext.write_dynamic_frame.from_options(frame=ChangeSchema_node1777782895329, connection_type="s3", format="glueparquet", connection_options={"path": "s3://jeven-stock-data-lake/processed/", "partitionKeys": []}, format_options={"compression": "snappy"}, transformation_ctx="AmazonS3_node1777797115910")

job.commit()