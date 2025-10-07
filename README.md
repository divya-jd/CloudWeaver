# ☁️ CloudWeaver – Automated AWS Infrastructure Orchestration & Monitoring

CloudWeaver is a fully automated cloud infrastructure orchestration project built using **Terraform** and **Python (Boto3)**.  
It provisions AWS environments (VPC, EC2, S3), deploys a **serverless Lambda** that responds to S3 events, and monitors live resource metrics — all within a reproducible, code-driven workflow.

---

## 🌐 Project Overview

| Layer | Description |
|-------|--------------|
| **Infrastructure-as-Code (IaC)** | Terraform automates VPC, Subnet, EC2, and S3 creation. |
| **Event-Driven Automation** | AWS Lambda automatically triggers on S3 uploads. |
| **Monitoring Layer** | Python scripts fetch EC2 & S3 metrics in real-time using CloudWatch. |
| **Lifecycle Management** | Scripts for automated deployment, monitoring, and teardown. |

---


## 🚀 Key Features

- **Zero-touch AWS provisioning** using Terraform.
- **S3 event-driven Lambda** to handle file upload triggers.
- **EC2 auto-monitoring** via Python + CloudWatch API.
- **Automated teardown** for cost efficiency.
- **Reusable IaC templates** for scalable multi-environment setups.

---

## 🧰 Tech Stack

| Category | Tools / Frameworks |
|-----------|--------------------|
| Languages | Python 3.9, HCL |
| AWS Services | EC2, S3, Lambda, CloudWatch, IAM, VPC |
| Frameworks | Terraform, Boto3 |
| DevOps | GitHub Actions (for optional CI/CD) |
| Architecture | Event-Driven · Infrastructure-as-Code · Cloud Automation |

---

## ⚙️ Setup & Deployment Guide

### **1️⃣ Prerequisites**

Before starting, ensure you have:
- [x] AWS account with programmatic access  
- [x] AWS CLI configured (`aws configure`)  
- [x] [Terraform](https://developer.hashicorp.com/terraform/downloads) installed  
- [x] Python ≥ 3.9 installed  
- [x] An IAM Role for Lambda with `AWSLambdaBasicExecutionRole` permissions  

---

### **2️⃣ Clone Repository**

```bash
git clone https://github.com/divya-jd/CloudWeaver.git
cd CloudWeaver

### **3️⃣ Initialize and Deploy Infrastructure

cd infrastructure
terraform init
terraform apply -auto-approve


### **4️⃣ Deploy the AWS Lambda Function

python scripts/lambda_deploy.py

### **5️⃣ Test the Workflow

aws s3 cp sample.txt s3://cloudweaver-storage-bucket/

### **6️⃣ Monitor EC2 Metrics

python scripts/resource_monitor.py


### **7️⃣ Cleanup Resources
python scripts/cleanup_resources.py

### Environment Variables (Optional):
If you want to manage credentials via .env:
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
AWS_DEFAULT_REGION=us-east-1

Then install:
pip install python-dotenv


👩‍💻 Author
Velankani Joise Divya 
📍 Atlanta, GA | MS CS @ Georgia State University
