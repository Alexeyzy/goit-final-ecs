resource "aws_ecr_repository" "app" {
  name                 = "${var.project_name}-app"
  image_tag_mutability = "MUTABLE"
  force_delete         = true

  tags = {
    Project   = var.project_name
    ManagedBy = "Terraform"
  }
}
