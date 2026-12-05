import sys

import boto3

# Usage: python s3_boto.py <bucket> <prefix>
s3 = boto3.client('s3')
bucket_name = sys.argv[1]
prefix = sys.argv[2]
key = prefix + 'hola.txt'

s3.upload_file('hola.txt', bucket_name, key)
print('Uploaded', key)

resp = s3.list_objects_v2(Bucket=bucket_name, Prefix=prefix)
for obj in resp.get('Contents', []):
    print('Listed', obj['Key'])

s3.download_file(bucket_name, key, 'hola_local.txt')
print('Downloaded to hola_local.txt')

s3.delete_object(Bucket=bucket_name, Key=key)
print('Deleted', key)
