output "project_name" {
  description = "Name of our project"
  value       = var.project_name
}

output "aws_region" {
  description = "AWS Region"
  value       = var.aws_region
}

output "ecr_repository_url" {
  description = "Docker image repository URL"
  value       = aws_ecr_repository.app.repository_url
}

output "dynamodb_table_name" {
  description = "DynamoDB Tasks table"
  value       = aws_dynamodb_table.tasks.name
}

output "ecs_task_role_arn" {
  description = "IAM Role used by the Flask application"
  value       = aws_iam_role.task.arn
}

output "vpc_id" {
  description = "Project VPC ID"
  value       = aws_vpc.main.id
}

output "public_subnet_ids" {
  description = "Public subnet IDs"
  value       = [for subnet in aws_subnet.public : subnet.id]
}

output "private_subnet_ids" {
  description = "Private subnet IDs"
  value       = [for subnet in aws_subnet.private : subnet.id]
}

output "alb_security_group_id" {
  description = "ALB Security Group ID"
  value       = aws_security_group.alb.id
}

output "ecs_security_group_id" {
  description = "ECS Security Group ID"
  value       = aws_security_group.ecs.id
}

output "alb_dns_name" {
  description = "Public ALB DNS name"
  value       = aws_lb.app.dns_name
}

output "alb_url" {
  description = "Public application URL"
  value       = "http://${aws_lb.app.dns_name}"
}

output "target_group_arn" {
  description = "ALB Target Group ARN"
  value       = aws_lb_target_group.app.arn
}

output "ecs_cluster_name" {
  description = "ECS Cluster name"
  value       = aws_ecs_cluster.main.name
}

output "ecs_service_name" {
  description = "ECS Service name"
  value       = aws_ecs_service.app.name
}

output "cloudwatch_log_group" {
  description = "CloudWatch Logs group"
  value       = aws_cloudwatch_log_group.ecs.name
}

output "sns_topic_arn" {
  description = "SNS Topic for CloudWatch alerts"
  value       = aws_sns_topic.alerts.arn
}

output "cloudwatch_alarm_name" {
  description = "ECS CPU Alarm"
  value       = aws_cloudwatch_metric_alarm.ecs_cpu_high.alarm_name
}
