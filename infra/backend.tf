terraform {
  required_version = ">= 1.10.0"
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.80"
    }
    random = { source = "hashicorp/random", version = "~> 3.6"
    }
  }
  backend "s3" {
    bucket       = "oas-final-tfstate-843012954014-gala"
    region       = "us-east-2"
    use_lockfile = true
  }
}