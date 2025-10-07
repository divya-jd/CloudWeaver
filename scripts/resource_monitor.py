import boto3
import datetime

ec2 = boto3.client('ec2')
cloudwatch = boto3.client('cloudwatch')

def monitor_instances():
    reservations = ec2.describe_instances()['Reservations']
    instances = [i['Instances'][0] for i in reservations]
    for instance in instances:
        id = instance['InstanceId']
        print(f"🔍 Checking metrics for instance: {id}")
        metrics = cloudwatch.get_metric_statistics(
            Namespace='AWS/EC2',
            MetricName='CPUUtilization',
            Dimensions=[{'Name': 'InstanceId', 'Value': id}],
            StartTime=datetime.datetime.utcnow() - datetime.timedelta(minutes=30),
            EndTime=datetime.datetime.utcnow(),
            Period=300,
            Statistics=['Average']
        )
        print(f"   Average CPU usage: {metrics['Datapoints'][0]['Average']:.2f}%")

if __name__ == "__main__":
    monitor_instances()
