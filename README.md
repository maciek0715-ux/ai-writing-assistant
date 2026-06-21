# AI Writing Assistant

Google Gemini を使ったマルチツール型のAIライティングアシスタント。Streamlit 製のシングルページアプリです。

## 機能

- **ブログ作成** — 記事本文・アウトライン生成
- **メール作成** — 返信文の生成・新規メール作成
- **要約** — 文章の要約・要点抽出
- **翻訳** — 多言語翻訳・言語自動検出
- **リライト** — 校正・トーン変換・文章拡張
- **タイトル生成** — タイトル・見出し案の生成
- **SNS投稿** — プラットフォーム別の投稿文生成・コンテンツ再利用

## セットアップ

```powershell
# 依存パッケージのインストール
pip install -r requirements.txt
```

`.env.example` を `.env` にコピーし、Gemini APIキーを設定します。

```
GEMINI_API_KEY=your_api_key_here
```

APIキーは起動後のサイドバーから入力することもできます。

## 起動

```powershell
streamlit run app.py
```

または `start.bat` を実行します。

## 構成

```
app.py          — サイドバーナビゲーション、UI、各ツールへのルーティング
config.py       — .env 読み込み、genai 設定、get_model() の提供
tools/          — 各ツールのプロンプト構築と Gemini API 呼び出し
```

モデルは `gemini-2.0-flash` を使用しています。
