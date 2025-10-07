###########################################
# CloudWeaver - S3 Storage Layer
###########################################

resource "aws_s3_bucket" "storage" {
  bucket = var.s3_bucket_name

  tags = {
    Name        = "CloudWeaver-Storage"
    Environment = var.environment
  }
}

resource "aws_s3_bucket_versioning" "versioning" {
  bucket = aws_s3_bucket.storage.id
  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_public_access_block" "public_access" {
  bucket                  = aws_s3_bucket.storage.id
  block_public_acls        = true
  block_public_policy      = true
  ignore_public_acls       = true
  restrict_public_buckets  = true
}
