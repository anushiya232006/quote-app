provider "aws" {
  region = "ap-southeast-1"
}

resource "aws_instance" "myserver" {
  ami           = "ami-0df7a207adb9748c7"
  instance_type = "t3.micro"

  tags = {
    Name = "Anu-Server"
  }
}