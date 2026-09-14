variable "aws_region" {
  description = "AWS region for the infrastructure"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Name used for CloudOps resources"
  type        = string
  default     = "cloudops"
}

variable "vpc_cidr" {
  description = "CIDR block for the VPC"
  type        = string
  default     = "10.0.0.0/16"
}


variable "db_password" {
  description = "RDS PostgreSQL password"
  type        = string
  sensitive   = true
}
