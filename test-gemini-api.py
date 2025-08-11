#!/usr/bin/env python3
"""
Gemini API テストスクリプト
n8nワークフローの代わりに直接Gemini APIをテストします
"""

import requests
import json
import sys
import os

# APIキーを環境変数から取得
API_KEY = os.getenv('GEMINI_API_KEY')
if not API_KEY:
    print("❌ エラー: GEMINI_API_KEY環境変数が設定されていません")
    print("実行方法: GEMINI_API_KEY=your_api_key python3 test-gemini-api.py")
    sys.exit(1)

# Gemini API エンドポイント (Gemini 2.5 Pro)  
MODEL = "gemini-2.5-pro"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={API_KEY}"

def test_gemini_api(query="こんにちは！今日はどんな日ですか？"):
    """Gemini APIをテスト"""
    
    # リクエストボディ
    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": query
                    }
                ]
            }
        ],
        "generationConfig": {
            "temperature": 0.7,
            "topK": 40,
            "topP": 0.95,
            "maxOutputTokens": 1024
        },
        "safetySettings": [
            {
                "category": "HARM_CATEGORY_HARASSMENT",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            },
            {
                "category": "HARM_CATEGORY_HATE_SPEECH",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            },
            {
                "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            },
            {
                "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            }
        ]
    }
    
    print(f"📤 送信中: {query}")
    print("-" * 50)
    
    try:
        # APIリクエスト
        response = requests.post(URL, json=payload)
        response.raise_for_status()
        
        # レスポンス解析
        data = response.json()
        
        if "candidates" in data and len(data["candidates"]) > 0:
            text = data["candidates"][0]["content"]["parts"][0]["text"]
            print(f"✅ 成功!")
            print(f"📥 Gemini応答:\n{text}")
            return {
                "success": True,
                "response": text,
                "model": MODEL
            }
        else:
            print(f"❌ エラー: レスポンスが空です")
            return {
                "success": False,
                "error": "No response from Gemini API"
            }
            
    except requests.exceptions.RequestException as e:
        print(f"❌ APIエラー: {e}")
        if hasattr(e.response, 'text'):
            print(f"詳細: {e.response.text}")
        return {
            "success": False,
            "error": str(e)
        }

if __name__ == "__main__":
    # コマンドライン引数から質問を取得
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
    else:
        query = "こんにちは！今日はどんな日ですか？"
    
    print("🤖 Gemini API テスト")
    print("=" * 50)
    result = test_gemini_api(query)
    print("=" * 50)
    
    # 結果をJSONファイルに保存
    with open("gemini-test-result.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f"💾 結果を gemini-test-result.json に保存しました")