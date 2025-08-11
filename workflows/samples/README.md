# Gemini AI サンプルワークフロー

このディレクトリには、Google Gemini APIを使用したn8nワークフローのサンプルが含まれています。

## 📁 ファイル構成

- `gemini-ai-chat.json` - Gemini APIを使用したチャットボットのワークフロー

## 🚀 セットアップ手順

### 1. Gemini API キーの取得

1. [Google AI Studio](https://makersuite.google.com/app/apikey) にアクセス
2. Googleアカウントでログイン
3. 「Create API key」をクリック
4. 生成されたAPIキーをコピー

### 2. 環境変数の設定

`.env`ファイルに以下を追加:

```bash
GEMINI_API_KEY=your_actual_api_key_here
```

### 3. ワークフローのインポート

1. n8nの管理画面にアクセス
2. 左サイドバーの「Workflows」をクリック
3. 「Import from File」を選択
4. `workflows/samples/gemini-ai-chat.json`を選択
5. 「Import」をクリック

## 📝 ワークフローの説明

### Gemini AI Chat Sample

このワークフローは以下のノードで構成されています：

1. **Webhook トリガー** 
   - エンドポイント: `/webhook/gemini-chat`
   - HTTPリクエストを受け付けます

2. **Gemini API Request**
   - Google Gemini Pro APIにリクエストを送信
   - 環境変数 `GEMINI_API_KEY` を使用
   - 安全性設定付き

3. **Format Response**
   - APIレスポンスを整形
   - エラーハンドリング

4. **Respond to Webhook**
   - JSONレスポンスを返却

## 🧪 テスト方法

### 1. ワークフローを有効化

n8n管理画面でワークフローを開き、右上の「Active」トグルをONにします。

### 2. APIエンドポイントをテスト

```bash
# デフォルトメッセージのテスト
curl -X POST http://localhost:5678/webhook/gemini-chat

# カスタムクエリのテスト
curl -X POST http://localhost:5678/webhook/gemini-chat \
  -H "Content-Type: application/json" \
  -d '{"query": "n8nとは何ですか？"}'
```

### 3. 期待されるレスポンス

```json
{
  "success": true,
  "response": "AIからの応答テキスト",
  "model": "gemini-pro",
  "timestamp": "2024-01-01T00:00:00.000Z"
}
```

## ⚙️ カスタマイズ

### 温度設定の調整

`generationConfig.temperature`を変更して、レスポンスの創造性を調整:
- `0.0` - 最も決定論的
- `0.7` - バランス型（デフォルト）
- `1.0` - 最も創造的

### 最大トークン数の変更

`generationConfig.maxOutputTokens`を調整:
- デフォルト: `1024`
- 最大: `2048`

### 安全性設定

`safetySettings`で各カテゴリのしきい値を調整:
- `BLOCK_NONE` - ブロックなし
- `BLOCK_ONLY_HIGH` - 高リスクのみブロック
- `BLOCK_MEDIUM_AND_ABOVE` - 中リスク以上をブロック（デフォルト）
- `BLOCK_LOW_AND_ABOVE` - 低リスク以上をブロック

## 🔒 セキュリティ注意事項

- APIキーは必ず環境変数で管理してください
- 本番環境では適切な認証機構を追加してください
- Rate Limitingの実装を検討してください
- CORS設定を適切に行ってください

## 📚 参考リンク

- [Gemini API Documentation](https://ai.google.dev/docs)
- [n8n Documentation](https://docs.n8n.io)
- [n8n HTTP Request Node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/)

## 🤝 サポート

問題が発生した場合は、以下を確認してください：

1. APIキーが正しく設定されているか
2. n8nサービスが正常に動作しているか
3. ネットワーク接続が正常か
4. Gemini APIのクォータ制限に達していないか