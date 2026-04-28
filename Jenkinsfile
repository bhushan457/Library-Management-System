pipeline {
    agent any

    environment {
        IMAGE_NAME = 'library-management-system'
        DOCKER_CREDS = 'dockerhub-credentials' // Add this in Jenkins Credentials
    }

    stages {
        stage('Checkout') {
            steps {
                // Checkout code from GitHub
                checkout scm
            }
        }

        stage('Test') {
            steps {
                echo 'Running basic tests or linting...'
                sh '''
                python3 -m venv venv
                . venv/bin/activate
                pip install -r requirements.txt
                # Example sanity check to see if syntax is valid
                python3 -m py_compile app.py
                '''
            }
        }

        stage('Docker Build') {
            steps {
                echo 'Building Docker Image...'
                sh "docker build -t ${IMAGE_NAME}:latest ."
            }
        }

        /* 
        Optional stage if pushing to DockerHub 
        stage('Docker Push') {
            steps {
                withCredentials([usernamePassword(credentialsId: env.DOCKER_CREDS, usernameVariable: 'USER', passwordVariable: 'PASS')]) {
                    sh "echo $PASS | docker login -u $USER --password-stdin"
                    sh "docker tag ${IMAGE_NAME}:latest $USER/${IMAGE_NAME}:latest"
                    sh "docker push $USER/${IMAGE_NAME}:latest"
                }
            }
        }
        */

        stage('Deploy to Kubernetes') {
            steps {
                echo 'Deploying to Kubernetes...'
                // Assumes kubectl is configured for the Jenkins user
                sh '''
                kubectl apply -f k8s/deployment.yaml
                kubectl apply -f k8s/service.yaml
                '''
            }
        }
    }

    post {
        success {
            echo "Pipeline executed successfully!"
        }
        failure {
            echo "Pipeline failed. Check Jenkins logs."
        }
    }
}
