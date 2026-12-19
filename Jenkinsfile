pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
    }

    environment {
        IMAGE_NAME = 'library-management-platform:v1.0.0'
        CONTAINER_NAME = 'library-ci-test'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv venv
                    venv/bin/python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Automated Testing') {
            steps {
                sh '''
                    mkdir -p reports
                    venv/bin/python -m pytest tests/ -v \
                    --cov=app \
                    --cov-report=term-missing \
                    --junitxml=reports/test-results.xml
                '''
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build -t $IMAGE_NAME .'
            }
        }

        stage('Docker Container Test') {
            steps {
                sh '''
                    docker rm -f $CONTAINER_NAME || true

                    docker run -d \
                    --name $CONTAINER_NAME \
                    -p 127.0.0.1:5002:5000 \
                    $IMAGE_NAME

                    curl --fail --retry 10 \
                    --retry-all-errors --retry-connrefused --retry-delay 2 \
                    http://127.0.0.1:5002/api/health
                '''
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true,
                  testResults: 'reports/test-results.xml'

            archiveArtifacts artifacts: 'reports/*.xml',
                             allowEmptyArchive: true

            sh 'docker rm -f $CONTAINER_NAME || true'
        }

        success {
            echo 'Pipeline completed successfully'
        }

        failure {
            echo 'Pipeline failed. Check console output.'
        }
    }
}
