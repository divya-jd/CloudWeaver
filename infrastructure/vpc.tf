###########################################
# CloudWeaver - VPC & Networking Layer
###########################################

resource "aws_vpc" "cloudweaver_vpc" {
  cidr_block           = var.vpc_cidr
  enable_dns_hostnames = true
  tags = {
    Name = "CloudWeaver-VPC"
    Environment = var.environment
  }
}

resource "aws_subnet" "public_subnet" {
  vpc_id                  = aws_vpc.cloudweaver_vpc.id
  cidr_block              = var.subnet_cidr
  map_public_ip_on_launch = true
  availability_zone       = var.aws_az
  tags = {
    Name = "CloudWeaver-Public-Subnet"
  }
}

resource "aws_internet_gateway" "cloudweaver_igw" {
  vpc_id = aws_vpc.cloudweaver_vpc.id
  tags = {
    Name = "CloudWeaver-IGW"
  }
}

resource "aws_route_table" "public_rt" {
  vpc_id = aws_vpc.cloudweaver_vpc.id

  route {
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.cloudweaver_igw.id
  }

  tags = {
    Name = "CloudWeaver-RT"
  }
}

resource "aws_route_table_association" "public_rt_assoc" {
  subnet_id      = aws_subnet.public_subnet.id
  route_table_id = aws_route_table.public_rt.id
}
