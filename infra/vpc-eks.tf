module "vpc" {
  source               = "terraform-aws-modules/vpc/aws"
  version              = "~> 5.14"
  name                 = local.name
  cidr                 = var.vpc_cidr
  azs                  = local.azs
  public_subnets       = ["10.20.0.0/24", "10.20.1.0/24"]
  private_subnets      = ["10.20.10.0/24", "10.20.11.0/24"]
  enable_nat_gateway   = true
  single_nat_gateway   = true
  enable_dns_hostnames = true
  enable_dns_support   = true
  public_subnet_tags = { "kubernetes.io/role/elb" = "1"
  }
  private_subnet_tags = { "kubernetes.io/role/internal-elb" = "1"
  }
  tags = local.tags
}
module "eks" {
  source                          = "terraform-aws-modules/eks/aws"
  version                         = "~> 20.31"
  cluster_name                    = local.name
  cluster_version                 = "1.35"
  cluster_endpoint_public_access  = true
  cluster_endpoint_private_access = true
  enable_irsa                     = true
  vpc_id                          = module.vpc.vpc_id
  subnet_ids                      = module.vpc.private_subnets
  eks_managed_node_groups = {
    default = {
      name           = "canete-workers"
      instance_types = [var.node_instance_type]
      min_size       = 2
      max_size       = 4
      desired_size   = 2
    }
  }
  tags = local.tags
}
resource "aws_iam_role" "alb_controller" {
  name               = "${local.name}-alb-controller"
  assume_role_policy = data.aws_iam_policy_document.alb_assume.json
  tags               = local.tags
}
data "aws_iam_policy_document" "alb_assume" {
  statement {
    actions = ["sts:AssumeRoleWithWebIdentity"]
    principals {
      type        = "Federated"
      identifiers = [module.eks.oidc_provider_arn]
    }
    condition {
      test     = "StringEquals"
      variable = "${replace(module.eks.cluster_oidc_issuer_url, "https://", "")}:sub"
      values   = ["system:serviceaccount:kube-system:aws-load-balancer-controller"]
    }
  }
}
resource "aws_iam_role_policy" "alb_controller" {
  role   = aws_iam_role.alb_controller.id
  policy = jsonencode({ Version = "2012-10-17", Statement = [{ Effect = "Allow", Action = ["elasticloadbalancing:Describe*", "ec2:Describe*", "ec2:CreateSecurityGroup", "ec2:CreateTags", "ec2:AuthorizeSecurityGroupIngress", "ec2:RevokeSecurityGroupIngress", "ec2:DeleteSecurityGroup", "elasticloadbalancing:Create*", "elasticloadbalancing:Modify*", "elasticloadbalancing:Delete*", "elasticloadbalancing:RegisterTargets", "elasticloadbalancing:DeregisterTargets", "elasticloadbalancing:AddTags", "elasticloadbalancing:RemoveTags", "iam:CreateServiceLinkedRole"], Resource = "*" }] })
}


resource "aws_iam_role" "app_secrets" {
  name               = "${local.name}-app-secrets"
  assume_role_policy = data.aws_iam_policy_document.app_secrets_assume.json
  tags               = local.tags
}
data "aws_iam_policy_document" "app_secrets_assume" {
  statement {
    actions = ["sts:AssumeRoleWithWebIdentity"]
    principals {
      type        = "Federated"
      identifiers = [module.eks.oidc_provider_arn]
    }
    condition {
      test     = "StringEquals"
      variable = "${replace(module.eks.cluster_oidc_issuer_url, "https://", "")}:sub"
      values   = ["system:serviceaccount:canete-prod:canete-app"]
    }
  }
}
resource "aws_iam_role_policy" "app_secrets" {
  role   = aws_iam_role.app_secrets.id
  policy = jsonencode({ Version = "2012-10-17", Statement = [{ Effect = "Allow", Action = ["secretsmanager:GetSecretValue", "secretsmanager:DescribeSecret"], Resource = [aws_secretsmanager_secret.db.arn] }] })
}

