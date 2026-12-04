variable "region" {
  type    = string
  default = "us-east-2"
}
variable "environment" {
  type    = string
  default = "prod"
}
variable "vpc_cidr" {
  type    = string
  default = "10.20.0.0/16"
}
variable "node_instance_type" {
  type    = string
  default = "t3.small"
  validation {
    condition     = contains(["t3.small", "c7i-flex.large"], var.node_instance_type)
    error_message = "Use t3.small or c7i-flex.large."
  }
}
variable "github_org" {
  type    = string
  default = "REPLACE_ORG"
}
variable "github_repo" {
  type    = string
  default = "oas-final-gala"
}
variable "github_branch" {
  type    = string
  default = "main"
}
variable "frontend_bucket_name" {
  type        = string
  description = "Globally unique static site bucket name."
}
variable "api_origin_domain" {
  type        = string
  description = "ALB DNS name after initial Ingress deployment."
}
variable "alert_email" {
  type    = string
  default = ""
}
variable "db_username" {
  type    = string
  default = "canete_app"
}