import boto3
import os
import zipfile
import json
from botocore.exceptions import ClientError

LAMBDA_NAME = "CloudWeaverAutoTrigger"
ZIP_FILE = "lambda_function.zip"
ROLE_ARN = "arn:aws:iam::<your-account-id>:role/LambdaExecutionRole"  # Replace this
RUNTIME = "python3.9"
HANDLER = "lambda_function.lambda_handler"
S3_TRIGGER_BUCKET = "cloudweaver-storage-bucket"

lambda_client = boto3.client('lambda')
s3 = boto3.client('s3')
iam = boto3.client('iam')

def zip_lambda_source():
    """Compress lambda_function.py into a ZIP archive for deployment."""
    with zipfile.ZipFile(ZIP_FILE, 'w', zipfile.ZIP_DEFLATED) as zipf:
        zipf.write('lambda_function.py')
    print(f"📦 Lambda source zipped as {ZIP_FILE}")

def create_or_update_lambda():
    """Create or update the Lambda function."""
    with open(ZIP_FILE, 'rb') as f:
        code_bytes = f.read()
    try:
        # Try creating a new Lambda
        response = lambda_client.create_function(
            FunctionName=LAMBDA_NAME,
            Runtime=RUNTIME,
            Role=ROLE_ARN,
            Handler=HANDLER,
            Code={'ZipFile': code_bytes},
            Timeout=30,
            MemorySize=128,
            Publish=True,
        )
        print(f"✅ Created new Lambda: {LAMBDA_NAME}")
    except ClientError as e:
        if e.response['Error']['Code'] == 'ResourceConflictException':
            # If it already exists, update instead
            response = lambda_client.update_function_code(
                FunctionName=LAMBDA_NAME,
                ZipFile=code_bytes,
                Publish=True,
            )
            print(f"♻️ Updated existing Lambda: {LAMBDA_NAME}")
        else:
            raise e

def add_s3_trigger():
    """Attach an S3 trigger to invoke Lambda when files are uploaded."""
    notification_config = {
        "LambdaFunctionConfigurations": [
            {
                "LambdaFunctionArn": f"arn:aws:lambda:<your-region>:<your-account-id>:function:{LAMBDA_NAME}",
                "Events": ["s3:ObjectCreated:*"]
            }
        ]
    }
    s3.put_bucket_notification_configuration(
        Bucket=S3_TRIGGER_BUCKET,
        NotificationConfiguration=notification_config
    )
    print(f"🔔 S3 trigger attached: invokes {LAMBDA_NAME} on new uploads.")

def main():
    print("🚀 Deploying AWS Lambda function...")
    zip_lambda_source()
    create_or_update_lambda()
    add_s3_trigger()
    print("🎉 Lambda deployment complete!")

if __name__ == "__main__":
    main()
