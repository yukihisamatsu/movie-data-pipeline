########################################
# AMI: Amazon Linux 2 (most recent)
########################################
data "aws_ami" "amazon_linux2" {
  most_recent = true
  owners      = ["amazon"]

  filter {
    name   = "name"
    values = ["amzn2-ami-hvm-*-x86_64-gp2"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}

########################################
# Security Group for EC2 (SSH only)
########################################
resource "aws_security_group" "ec2_sg" {
  name   = "ec2_sg"
  vpc_id = aws_vpc.main.id

  ingress {
    description = "SSH"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"] # 学習用。できれば自分のIPに絞る
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

########################################
# SSH key pair
# 事前に ~/.ssh/id_rsa.pub が必要
########################################
resource "aws_key_pair" "deployer" {
  key_name   = "movie"
  public_key = file("~/.ssh/id_rsa.pub")
}

########################################
# EC2 instance
########################################
resource "aws_instance" "pipeline" {
  ami                    = data.aws_ami.amazon_linux2.id
  instance_type          = "t3.micro"
  subnet_id              = aws_subnet.public_subnet_1.id
  vpc_security_group_ids = [aws_security_group.ec2_sg.id]
  key_name               = aws_key_pair.deployer.key_name

  associate_public_ip_address = true

  tags = {
    Name = "movie-data-pipeline-ec2"
  }
}
