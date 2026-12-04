provider "aws" {
  region = var.region
  default_tags {
    tags = { Proyecto = "AP10", Alumno = "Gala-Anthony"
    }
  }
}
data "aws_availability_zones" "available" {
  state = "available"
}
locals {
  name = "canete-${var.environment}"
  azs  = slice(data.aws_availability_zones.available.names, 0, 2)
  tags = { Proyecto = "AP10", Alumno = "Gala-Anthony"
  }
}