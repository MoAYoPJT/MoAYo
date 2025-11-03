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
                    sh 'cp $ENV_FILE ./.env.production'
                    sh 'echo "Running docker-compose to deploy containers"'
                    
                    sh 'docker compose -f compose.prod.yml up --build -d'
                }
            }
        }
        stage('Verify Health') {
            steps {
                script {
                    sh '''
                        MAX_RETRIES=12 # 2 minutes timeout (12 * 10 seconds)
                        RETRY_INTERVAL=10

                        for i in $(seq 1 $MAX_RETRIES); do
                            echo "Checking container health (attempt $i/$MAX_RETRIES)..."
                            # Get the status of all services defined in compose.prod.yml
                            SERVICE_STATUSES=$(docker compose -f compose.prod.yml ps --services --format "{{.Name}} {{.Status}}")

                            ALL_HEALTHY=true
                            if [ -z "$SERVICE_STATUSES" ]; then
                                echo "No services found or services not yet started. Retrying..."
                                ALL_HEALTHY=false
                            else
                                echo "Current service statuses:"
                                echo "$SERVICE_STATUSES"
                                while IFS= read -r line; do
                                    if [[ ! "$line" =~ "running (healthy)" ]]; then
                                        ALL_HEALTHY=false
                                        break
                                    fi
                                done <<< "$SERVICE_STATUSES"
                            fi

                            if $ALL_HEALTHY; then
                                echo "All containers are healthy!"
                                break
                            else
                                echo "Some containers are not yet healthy or running. Retrying in $RETRY_INTERVAL seconds..."
                                sleep $RETRY_INTERVAL
                            fi

                            if [ $i -eq $MAX_RETRIES ]; then
                                echo "Timeout: Containers did not become healthy within the expected time."
                                docker compose -f compose.prod.yml ps
                                exit 1
                            fi
                        done
                    '''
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