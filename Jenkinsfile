pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        buildDiscarder(logRotator(numToKeepStr: '20'))
    }

    // Автоматичний запуск: Jenkins перевіряє репозиторій на нові коміти кожні ~5 хвилин
    triggers {
        pollSCM('H/5 * * * *')
    }

    environment {
        PYTHONPATH = '.'
        HEADLESS   = 'true'
    }

    stages {
        stage('Checkout') {
            steps {
                // Код береться з репозиторію та гілки, вказаних у налаштуваннях job (*/main)
                checkout scm
                sh 'git log -1 --oneline'
            }
        }

        stage('Static Code Analysis') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install --quiet --upgrade pip pylint
                    STATUS=0
                    pylint --recursive=y --fail-under=8 features/ pages/ > pylint-report.txt || STATUS=$?
                    cat pylint-report.txt
                    exit $STATUS
                '''
            }
            post {
                always {
                    archiveArtifacts artifacts: 'pylint-report.txt', allowEmptyArchive: true
                }
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    . .venv/bin/activate
                    pip install --quiet -r requirements.txt
                    pip list | grep -i -E "selenium|behave|allure|pylint"
                '''
            }
        }

        stage('Run UI Tests') {
            steps {
                sh 'rm -rf allure-results'
                script {
                    catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
                        sh '''
                            . .venv/bin/activate
                            behave -f allure_behave.formatter:AllureFormatter -o allure-results -f pretty
                        '''
                    }
                }
            }
        }
    }

    post {
        always {
            allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
        }
        success {
            echo 'Pipeline passed: lint OK, all tests green.'
        }
        unstable {
            echo 'Some UI tests failed - see Allure Report.'
        }
        failure {
            echo 'Pipeline failed.'
        }
    }
}
