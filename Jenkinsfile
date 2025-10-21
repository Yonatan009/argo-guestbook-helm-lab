pipeline {
  agent any
  options { timestamps() }

  environment {
    DOCKER_REPO = "yonatan009/guestbook"  
    TAG         = "${env.BUILD_NUMBER}"     
  }

  stages {
    stage('Checkout') {
      steps { checkout scm }
    }

    stage('Build & Push Docker') {
      steps {
        withCredentials([usernamePassword(credentialsId: 'dockerhub-creds',
                          usernameVariable: 'DH_USER', passwordVariable: 'DH_PASS')]) {
          sh """
            docker build -t ${DOCKER_REPO}:${TAG} .
            echo "$DH_PASS" | docker login -u "$DH_USER" --password-stdin
            docker push ${DOCKER_REPO}:${TAG}
            docker logout
          """
        }
      }
    }
  }

  post {
    success {
      echo "Pushed image: ${DOCKER_REPO}:${TAG}"
    }
  }
}
