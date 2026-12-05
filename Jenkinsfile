pipeline {
    agent any

    environment {
        IMAGE = "ammnna11/cicd-build-prediction:latest"
    }

    stages {

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t $IMAGE .'
            }
        }

        stage('Push Docker Image') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'ammnaa11',
                        passwordVariable: 'dckr_pat_6YhbWgCbS_2vWzyTal1r1OA8-Xo'
                    )
                ]) {
                    sh '''
                        echo "$DOCKER_PASS" | docker login \
                        -u "$DOCKER_USER" --password-stdin

                        docker push $IMAGE

                        docker logout
                    '''
                }
            }
        }

        stage('Deploy Application') {
            steps {
                sh 'docker compose up -d'
            }
        }
    }
}
