variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "ap-southeast-1"
}

variable "environment" {
  description = "Environment name"
  type        = string
  default     = "dev"
}

variable "project_name" {
  description = "Project name used in resource names"
  type        = string
  default     = "capstone"
}

variable "ami_id" {
  description = "Amazon Linux 2023 AMI ID for ap-southeast-1"
  type        = string
  default     = "ami-060de26aaf47d9bcd"
}

variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t3.micro"
}

variable "key_name" {
  description = "Name of your EC2 key pair"
  type        = string
  default     = "my-first-key"
}

variable "aws_account_id" {
  description = "Your AWS account ID"
  type        = string
  default     = "806528484382"
}

variable "ecr_repository_name" {
  description = "Name of the ECR repository"
  type        = string
  default     = "capstone-app"
}

variable "app_version" {
  description = "Application version to deploy"
  type        = string
  default     = "latest"
}