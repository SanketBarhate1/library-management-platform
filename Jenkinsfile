pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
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
                    venv/bin/python -m pytest tests/ -v --cov=app --cov-report=term-missing --junitxml=reports/test-results.xml
                '''
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'reports/test-results.xml'
            archiveArtifacts artifacts: 'reports/*.xml', allowEmptyArchive: true
        }

        success {
            echo 'Pipeline completed successfully'
        }

        failure {
            echo 'Pipeline failed. Check console output.'
        }
    }
}
