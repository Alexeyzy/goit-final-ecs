# DevOps Task Board — Final Project

A Flask task management application deployed on AWS using Docker, Terraform, and ECS Fargate.

## Technologies

- Python Flask, Gunicorn, Docker
- AWS ECS Fargate, Amazon ECR
- Application Load Balancer
- Amazon DynamoDB
- VPC, IAM, Security Groups
- CloudWatch Logs, Alarms, SNS
- ECS Auto Scaling
- Terraform (Infrastructure as Code)

## Requirements

- AWS CloudShell in `us-east-1`
- Terraform, Docker, AWS CLI, Git
- AWS IAM permissions for the required services
- GoIT corporate AWS account: IAM roles use the `focc-` prefix and the required permissions boundary

## Deployment

### 1. Clone and initialize

```bash
git clone https://github.com/Alexeyzy/goit-final-ecs.git
cd goit-final-ecs/terraform/infrastructure

export AWS_DEFAULT_REGION=us-east-1
export TF_DATA_DIR=/tmp/goit-final-ecs-tfdata

terraform init
terraform validate
```

For optional SNS email notifications, create `terraform.tfvars` with:

```hcl
alert_email = "your-email@example.com"
```

### 2. Create IAM roles and ECR

```bash
terraform apply \
  -target=aws_iam_role.task \
  -target=aws_iam_role.execution \
  -target=aws_ecr_repository.app
```

### 3. Build and push Docker image

```bash
cd ~/goit-final-ecs

docker build -t goit-final-app:local ./app

ECR_URL=$(aws ecr describe-repositories \
  --repository-names goit-final-ecs-app \
  --region us-east-1 \
  --query 'repositories[0].repositoryUri' \
  --output text)

aws ecr get-login-password --region us-east-1 \
  | docker login --username AWS --password-stdin "${ECR_URL%%/*}"

docker tag goit-final-app:local "$ECR_URL:v1"
docker push "$ECR_URL:v1"
```

### 4. Deploy AWS infrastructure

```bash
cd ~/goit-final-ecs/terraform/infrastructure

terraform plan
terraform apply
```

Terraform creates the VPC, subnets, ALB, ECS service, DynamoDB, monitoring, and Auto Scaling.

### 5. Verify deployment

```bash
terraform output -raw alb_url

ALB_URL=$(terraform output -raw alb_url)

curl -i "$ALB_URL/health"
curl -sS "$ALB_URL/api/tasks"
```

Open the ALB URL in a browser to access DevOps Task Board.

Expected health response:

```json
{"status":"healthy"}
```

Confirm the SNS email subscription if notifications are enabled.

## API Endpoints

- `GET /` — web interface
- `GET /health` — application health
- `GET /api/tasks` — list tasks
- `POST /api/tasks` — create task

Tasks are stored in Amazon DynamoDB.

## Cleanup

AWS resources may generate costs while running.

After testing and taking screenshots:

```bash
cd ~/goit-final-ecs/terraform/infrastructure
terraform destroy
```

Confirm with `yes`.

Keep the Terraform state file until cleanup is complete.
Run `terraform init` again if CloudShell removes the temporary provider cache.

## Source Code

GitHub: https://github.com/Alexeyzy/goit-final-ecs
