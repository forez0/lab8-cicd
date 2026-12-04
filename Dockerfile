FROM jenkins/jenkins:lts

USER root

ARG ALLURE_VERSION=2.30.0

# Python + Chromium/Chromedriver (headless browser for Selenium inside the container)
RUN apt-get update && apt-get install -y --no-install-recommends \
        python3 python3-pip python3-venv \
        chromium chromium-driver \
        curl ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Allure commandline
RUN curl -o allure.tgz -Ls https://github.com/allure-framework/allure2/releases/download/${ALLURE_VERSION}/allure-${ALLURE_VERSION}.tgz \
    && tar -zxvf allure.tgz -C /opt/ \
    && ln -s /opt/allure-${ALLURE_VERSION}/bin/allure /usr/bin/allure \
    && rm allure.tgz

USER jenkins

# Required Jenkins plugins (Pipeline, Git, Stage View, Allure)
RUN jenkins-plugin-cli --plugins workflow-aggregator git pipeline-stage-view allure-jenkins-plugin
