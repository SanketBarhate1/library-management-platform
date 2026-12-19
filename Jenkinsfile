pipeline {
    agent any

    triggers {
        pollSCM('H/5 * * * *')
    }

    options {
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
    }

    environment {
        IMAGE_NAME = 'library-management-platform'
        CONTAINER_NAME = 'library-ci-test'
        KUBECONFIG = '/var/lib/jenkins/.kube/config'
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
                sh '''
                    docker build -t $IMAGE_NAME:$BUILD_NUMBER .
                '''
            }
        }

        stage('Docker Container Test') {
            steps {
                sh '''
                    docker rm -f $CONTAINER_NAME || true

                    docker run -d \
                    --name $CONTAINER_NAME \
                    -p 127.0.0.1:5002:5000 \
                    $IMAGE_NAME:$BUILD_NUMBER

                    curl --fail --retry 10 \
                    --retry-all-errors \
                    --retry-connrefused --retry-delay 2 \
                    http://127.0.0.1:5002/api/health
                '''
            }
        }

        stage('Load Image into Minikube') {
            steps {
                sh '''
                    docker save $IMAGE_NAME:$BUILD_NUMBER |
                    docker exec -i minikube ctr -n k8s.io images import -
                '''
            }
        }

        stage('Kubernetes Deployment') {
            steps {
                sh '''
                    sed "s|image: library-management-platform:v1.0.0|image: $IMAGE_NAME:$BUILD_NUMBER|" \
                    k8s/deployment.yaml | kubectl apply -f -

                    kubectl apply -f k8s/service.yaml
                '''
            }
        }

        stage('Rollout Verification') {
            steps {
                sh '''
                    kubectl rollout status deployment/library-deployment --timeout=180s
                    kubectl get deployments
                    kubectl get pods -o wide
                    kubectl get services
                '''
            }
        }

        stage('Health API Verification') {
            steps {
                sh '''
                    NODE_IP=$(kubectl get node minikube -o jsonpath='{.status.addresses[?(@.type=="InternalIP")].address}')

                    curl --fail --retry 10 \
                    --retry-all-errors --retry-delay 2 \
                    http://$NODE_IP:30080/api/health

                    echo

                    curl --fail http://$NODE_IP:30080/api/books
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
            echo 'Complete CI/CD Pipeline Successful'
        }

        failure {
            echo 'CI/CD Pipeline Failed. Check Console Output.'
        }
    }
}
