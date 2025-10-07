
---

### 🐍 `main.py`
```python
import boto3
import json
import os

# Initialize AWS clients
ec2 = boto3.client('ec2')
s3 = boto3.client('s3')
lambda_client = boto3.client('lambda')

def create_bucket(bucket_name):
    s3.create_bucket(Bucket=bucket_name)
    print(f"✅ S3 bucket created: {bucket_name}")

def launch_ec2():
    response = ec2.run_instances(
        ImageId='ami-0c02fb55956c7d316',  # Amazon Linux 2
        InstanceType='t2.micro',
        MinCount=1,
        MaxCount=1
    )
    instance_id = response['Instances'][0]['InstanceId']
    print(f"✅ EC2 instance launched: {instance_id}")
    return instance_id

def deploy_lambda():
    with open('lambda_function.zip', 'rb') as f:
        code = f.read()
    lambda_client.create_function(
        FunctionName='CloudWeaverAutoTrigger',
        Runtime='python3.9',
        Role='arn:aws:iam::<your-account-id>:role/LambdaExecutionRole',
        Handler='lambda_function.lambda_handler',
        Code={'ZipFile': code}
    )
    print("✅ Lambda function deployed successfully.")

if __name__ == "__main__":
    print("🚀 Deploying CloudWeaver resources...")
    create_bucket("cloudweaver-storage-bucket")
    launch_ec2()
    deploy_lambda()
    print("🎉 Infrastructure deployed successfully!")
