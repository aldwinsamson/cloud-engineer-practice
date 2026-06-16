output "ecr_repository_url" {
  description = "URL of the ECR repository"
  value       = aws_ecr_repository.app.repository_url
}

output "instance_id" {
  description = "EC2 instance ID"
  value       = aws_instance.app_server.id
}

output "instance_public_ip" {
  description = "Public IP of the EC2 instance"
  value       = aws_instance.app_server.public_ip
}

output "website_url" {
  description = "URL to access the application"
  value       = "http://${aws_instance.app_server.public_ip}"
}

output "health_check_url" {
  description = "URL to check application health"
  value       = "http://${aws_instance.app_server.public_ip}/health"
}

output "ssh_command" {
  description = "SSH command to connect to the server"
  value       = "ssh -i my-first-key.pem ec2-user@${aws_instance.app_server.public_ip}"
}

output "docker_run_command" {
  description = "Command to pull and run the image manually"
  value       = "docker pull ${aws_ecr_repository.app.repository_url}:latest"
}

output "cloudwatch_log_group" {
  description = "CloudWatch log group name"
  value       = aws_cloudwatch_log_group.app_logs.name
}