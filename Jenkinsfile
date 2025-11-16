pipeline {
    agent { label 'built-in' }
    
    stages {
        stage('Clone') {
            steps {
                git branch: 'develop', // will be updated
                credentialsId: 'jeonghyunheo',
                url: 'https://lab.ssafy.com/s13-final/S13P31S301.git'
            }
        }
        stage('Deploy') {
            steps {
                withCredentials([file(credentialsId: 'prod-env-file', variable: 'ENV_FILE')]) {
                    // This 'sh' block is now inside withCredentials
                    
                    // 1. Copy the secret file from its secure temp path (stored in $ENV_FILE)
                    //    to the correct name ('.env.production') in the workspace.
                    sh 'cp $ENV_FILE ./.env'
                    sh 'cp $ENV_FILE ./.env.production'
                    sh 'echo "Running docker-compose to deploy containers"'
                    
                    sh 'docker compose -f compose.prod.yml up --build -d'
                }
            }
        }
    }
    post {
        // This runs after all stages are finished
        always {
            echo 'Pipeline finished.'
            // cleanWs() is good practice. It removes the source code 
            // from the workspace but does NOT stop your Docker containers.
            // cleanWs()
        }
        success {
            echo 'Pipeline succeeded!'
        }
        failure {
            echo 'Pipeline failed.'
        }
    }
} 
