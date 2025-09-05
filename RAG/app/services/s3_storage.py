import boto3
from botocore.exceptions import ClientError
from config import Config
from typing import Optional, BinaryIO

class S3Storage:
    def __init__(self):
        """
        Initialize the S3 client using credentials from Config.
        """
        self.s3 = boto3.client(
            's3',
            aws_access_key_id=Config.AWS_ACCESS_KEY,
            aws_secret_access_key=Config.AWS_SECRET_KEY
        )
        self.bucket = Config.AWS_BUCKET_NAME

    def upload_file(self, file_obj: BinaryIO, filename: str) -> bool:
        """
        Upload a file object to S3.

        Args:
            file_obj (BinaryIO): The file object to upload.
            filename (str): The destination filename in S3.

        Returns:
            bool: True if upload was successful, False otherwise.
        """
        try:
            self.s3.upload_fileobj(file_obj, self.bucket, filename)
            print(f"File '{filename}' uploaded successfully to bucket '{self.bucket}'.")
            return True
        except ClientError as e:
            print(f"Error uploading file '{filename}': {e}")
            return False

    def get_file(self, filename: str) -> Optional[BinaryIO]:
        """
        Retrieve a file from S3.

        Args:
            filename (str): The filename in S3 to retrieve.

        Returns:
            BinaryIO | None: File-like object if successful, None otherwise.
        """
        try:
            response = self.s3.get_object(Bucket=self.bucket, Key=filename)
            print(f"File '{filename}' retrieved successfully from bucket '{self.bucket}'.")
            return response['Body']  # 'Body' is a StreamingBody object
        except ClientError as e:
            print(f"Error retrieving file '{filename}': {e}")
            return None
