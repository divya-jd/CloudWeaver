###########################################
# CloudWeaver - Outputs
###########################################

output "vpc_id" {
  description = "The ID of the CloudWeaver VPC"
  value       = aws_vpc.cloudweaver_vpc.id
}

output "subnet_id" {
  description = "Public subnet ID"
  value       = aws_subnet.public_subnet.id
}

output "instance_public_ip" {
  description = "Public IP address of the EC2 instance"
  value       = aws_instance.app_server.public_ip
}

output "s3_bucket_name" {
  description = "Name of the created S3 bucket"
  value       = aws_s3_bucket.storage.bucket
}

output "security_group_id" {
  description = "Security Group ID for the EC2 instance"
  value       = aws_security_group.ec2_sg.id
}
