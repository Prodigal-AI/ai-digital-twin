import yaml
import os

K8S_TEMPLATE = """
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ai-digital-twin
spec:
  replicas: 2
  selector:
    matchLabels:
      app: ai-digital-twin
  template:
    metadata:
      labels:
        app: ai-digital-twin
    spec:
      containers:
      - name: app
        image: ai-digital-twin:latest
        ports:
        - containerPort: 8000
        envFrom:
        - configMapRef:
            name: twin-config
"""

COMPOSE_TEMPLATE = """
services:
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      - POSTGRES_SERVER=db
  db:
    image: postgres:15-alpine
    environment:
      - POSTGRES_PASSWORD=postgres
"""

def generate_deployment_config(target: str, output_path: str):
    if target == "k8s":
        content = K8S_TEMPLATE
    else:
        content = COMPOSE_TEMPLATE
        
    with open(output_path, "w") as f:
        f.write(content)
    return output_path
