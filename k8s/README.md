# Kubernetes manifests

Apply everything: `kubectl apply -f k8s/`

## Secrets (not in git, create once per cluster)

```bash
MONGO_PW=$(openssl rand -hex 16)
kubectl create secret generic mongo-credentials -n devlab \
  --from-literal=username=devlab \
  --from-literal=password="$MONGO_PW" \
  --from-literal=uri="mongodb://devlab:${MONGO_PW}@mongo:27017/?authSource=admin"
```