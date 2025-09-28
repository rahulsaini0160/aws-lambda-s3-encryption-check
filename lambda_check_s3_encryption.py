import boto3

def lambda_handler(event, context):
    s3 = boto3.client('s3')
    response = s3.list_buckets()
    unencrypted_buckets = []

    for bucket in response['Buckets']:
        bucket_name = bucket['Name']
        try:
            enc = s3.get_bucket_encryption(Bucket=bucket_name)
            rules = enc['ServerSideEncryptionConfiguration']['Rules']
        except s3.exceptions.ClientError as e:
            error_code = e.response['Error']['Code']
            if error_code == 'ServerSideEncryptionConfigurationNotFoundError':
                unencrypted_buckets.append(bucket_name)
            else:
                print(f"Error checking bucket {bucket_name}: {e}")

    if unencrypted_buckets:
        print(f"Buckets without server-side encryption: {unencrypted_buckets}")
    else:
        print("All buckets have server-side encryption enabled.")
