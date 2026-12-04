output "cluster_name" {
  value = module.eks.cluster_name
}
output "rds_endpoint" {
  value = aws_db_instance.db.address
}
output "db_secret_arn" {
  value = aws_secretsmanager_secret.db.arn
}
output "ecr_urls" { value = { for k, v in aws_ecr_repository.services : k => v.repository_url } }
output "cloudfront_domain" {
  value = aws_cloudfront_distribution.site.domain_name
}
output "github_actions_role_arn" {
  value = aws_iam_role.github.arn
}
output "sns_topic_arn" {
  value = aws_sns_topic.alerts.arn
}
output "app_secrets_role_arn" {
  value = aws_iam_role.app_secrets.arn
}
output "alb_controller_role_arn" {
  value = aws_iam_role.alb_controller.arn
}