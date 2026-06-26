import os
import logging

try:
    import boto3
    BOTO3_AVAILABLE = True
except ImportError:
    BOTO3_AVAILABLE = False

from src.constant.env_variable import AWS_SECRET_ACCESS_KEY_ENV_KEY, AWS_ACCESS_KEY_ID_ENV_KEY, REGION_NAME


class S3Client:
    s3_client = None
    s3_resource = None

    def __init__(self, region_name=REGION_NAME):
        self.is_active = False
        
        if not BOTO3_AVAILABLE:
            logging.warning("boto3 package is not installed or available. AWS S3 functionality will be disabled.")
            return

        __access_key_id = os.getenv(AWS_ACCESS_KEY_ID_ENV_KEY)
        __secret_access_key = os.getenv(AWS_SECRET_ACCESS_KEY_ENV_KEY)
        
        if __access_key_id is None or __secret_access_key is None:
            logging.warning("AWS S3 environment variables are not set. S3 integration will run in offline/local fallback mode.")
            return

        try:
            if S3Client.s3_resource is None or S3Client.s3_client is None:
                S3Client.s3_resource = boto3.resource(
                    's3',
                    aws_access_key_id=__access_key_id,
                    aws_secret_access_key=__secret_access_key,
                    region_name=region_name
                )
                S3Client.s3_client = boto3.client(
                    's3',
                    aws_access_key_id=__access_key_id,
                    aws_secret_access_key=__secret_access_key,
                    region_name=region_name
                )
            self.s3_resource = S3Client.s3_resource
            self.s3_client = S3Client.s3_client
            self.is_active = True
            logging.info("S3Client connected successfully to AWS S3.")
        except Exception as e:
            logging.warning(f"Failed to connect to AWS S3: {e}. Running in local fallback mode.")

        
