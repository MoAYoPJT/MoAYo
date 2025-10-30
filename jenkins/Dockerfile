FROM jenkins/jenkins:lts-jdk21

USER root

RUN apt-get update && apt-get install -y curl

RUN curl -L "https://github.com/docker/compose/releases/download/1.29.2/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose

RUN chmod +x /usr/local/bin/docker-compose

USER jenkins
