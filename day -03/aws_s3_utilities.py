import boto3

s3 = boto3.client(
    "s3",
    region_name="eu-north-1"
)

bucket_name = "sattu-nai-1234"  # lowercase + hyphen only

s3.create_bucket(
    Bucket=bucket_name,
    CreateBucketConfiguration={
        "LocationConstraint": "eu-north-1"
    }
)

print("Bucket created:", bucket_name)

