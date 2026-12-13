variable "image_name" {
  type    = string
  default = "nginx:alpine"
}

variable "container_name" {
  type    = string
  default = "tf-web-server"
}

variable "external_port" {
  type    = number
  default = 8081
}
