# n8n Local & GKE Deployment

n8nをローカル環境で動かし、将来的にGKEにデプロイするための構成です。

## 構成内容

- **Docker Compose**: ローカル開発環境
- **Kubernetes マニフェスト**: 基本的なK8s展開用
- **Helm Chart**: GKE本番環境用
- **PostgreSQL**: 設定値・データ保存用データベース

## ローカル環境のセットアップ

### 1. 環境変数の設定

```bash
cp .env.example .env
# .envファイルを編集して、パスワードやキーを設定
```

### 2. Docker Composeで起動

```bash
docker-compose up -d
```

### 3. アクセス

- URL: http://localhost:5678
- 認証: .envで設定したユーザー名とパスワード

## Kubernetes展開（ローカルテスト用）

### 1. Minikubeやkind等でローカルK8sクラスタを起動

```bash
minikube start
```

### 2. シークレットの更新

```bash
# k8s/base/postgres-secret.yaml と n8n-secret.yaml のパスワードを更新
```

### 3. デプロイ

```bash
kubectl apply -k k8s/base/
```

## GKE展開

### 1. GKEクラスタの作成

```bash
gcloud container clusters create n8n-cluster \
  --zone asia-northeast1-a \
  --num-nodes 3 \
  --machine-type n2-standard-2
```

### 2. Helm依存関係の更新

```bash
cd helm/n8n
helm dependency update
```

### 3. values-gke.yamlの編集

```bash
# helm/n8n/values-gke.yaml を編集
# - ドメイン名
# - パスワード
# - 暗号化キー
```

### 4. Helmでデプロイ

```bash
helm install n8n ./helm/n8n \
  -f ./helm/n8n/values-gke.yaml \
  --create-namespace \
  --namespace n8n
```

### 5. 状態確認

```bash
kubectl get all -n n8n
helm status n8n -n n8n
```

## セキュリティ設定

### 必ず変更すべき項目

1. **N8N_ENCRYPTION_KEY**: 32文字のランダムな文字列
2. **PostgreSQLパスワード**: 強力なパスワード
3. **管理者パスワード**: 強力なパスワード

### 暗号化キーの生成例

```bash
openssl rand -hex 16
```

## バックアップ

### PostgreSQLバックアップ

```bash
# ローカル環境
docker-compose exec postgres pg_dump -U n8n n8n > backup.sql

# K8s環境
kubectl exec -n n8n postgres-pod-name -- pg_dump -U n8n n8n > backup.sql
```

### リストア

```bash
# ローカル環境
docker-compose exec -T postgres psql -U n8n n8n < backup.sql

# K8s環境
kubectl exec -i -n n8n postgres-pod-name -- psql -U n8n n8n < backup.sql
```

## トラブルシューティング

### n8nが起動しない

- PostgreSQLの接続を確認
- 環境変数が正しく設定されているか確認
- ログを確認: `kubectl logs -n n8n deployment/n8n`

### データが保存されない

- PersistentVolumeが正しくマウントされているか確認
- PostgreSQLの接続情報を確認

## 監視とロギング

GKE環境では以下を推奨:

- Cloud Monitoring
- Cloud Logging
- Uptime Checks

## スケーリング

### 手動スケーリング

```bash
kubectl scale deployment n8n -n n8n --replicas=3
```

### 自動スケーリング（HPA有効時）

values-gke.yamlで`autoscaling.enabled: true`に設定済み

## アップグレード

### Helmチャートのアップグレード

```bash
helm upgrade n8n ./helm/n8n \
  -f ./helm/n8n/values-gke.yaml \
  -n n8n
```

## ライセンス

n8nは Fair-code license で提供されています。
詳細: https://github.com/n8n-io/n8n/blob/master/LICENSE.md