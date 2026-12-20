# DevOps Task Board — Final Project

AWS infrastructure deployed with Terraform.

## Technologies
- Python Flask + Docker
- Amazon ECS Fargate + ECR
- Application Load Balancer + Auto Scaling
- DynamoDB
- VPC, IAM, Security Groups
- CloudWatch + SNS

## Deployment
1. Initialize Terraform.
2. Create ECR repository.
3. Build and push Docker image with tag v1.
4. Deploy remaining infrastructure.
5. Test the ALB URL and CloudWatch metrics.

## Terraform commands
terraform init
terraform validate
terraform plan
terraform apply
terraform destroy

## Application
GET /health
GET /api/tasks
POST /api/tasks
