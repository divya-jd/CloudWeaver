import boto3

ec2 = boto3.client('ec2')
s3 = boto3.client('s3')

def cleanup():
    print("⚠️ Deleting EC2 instances...")
    for r in ec2.describe_instances()['Reservations']:
        for i in r['Instances']:
            ec2.terminate_instances(InstanceIds=[i['InstanceId']])
    print("✅ EC2 terminated.")

    print("⚠️ Deleting S3 buckets...")
    for bucket in s3.list_buckets()['Buckets']:
        name = bucket['Name']
        try:
            s3.delete_bucket(Bucket=name)
            print(f"✅ Deleted bucket: {name}")
        except:
            pass

if __name__ == "__main__":
    cleanup()
