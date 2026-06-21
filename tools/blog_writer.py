from config import get_model

def generate_blog_post(
    topic: str,
    tone: str,
    target_audience: str,
    word_count: int,
    keywords: str,
    language: str,
) -> str:
    model = get_model(temperature=0.75)
    keywords_line = f"- キーワード: {keywords}" if keywords else ""
    prompt = f"""あなたはプロのブログライターです。以下の条件でブログ記事を執筆してください。

## 条件
- テーマ: {topic}
- 文体・トーン: {tone}
- ターゲット読者: {target_audience}
- 目標文字数: 約{word_count}文字
{keywords_line}
- 執筆言語: {language}

## 要件
- 読者を引き付ける魅力的な導入部を書く
- 見出し（H2, H3）を使って読みやすく構成する
- 具体的な例や数字を交えて説得力を持たせる
- 最後に行動を促すまとめを書く
- Markdown形式で出力する

それでは記事を執筆してください。"""
    response = model.generate_content(prompt)
    return response.text


def generate_blog_outline(topic: str, language: str) -> str:
    model = get_model(temperature=0.7)
    prompt = f"""テーマ「{topic}」についてのブログ記事のアウトラインを作成してください。

言語: {language}

以下の形式で出力してください：
- タイトル候補（3案）
- 導入部のポイント
- H2見出し（4〜6個）とその下のH3見出し（各2〜3個）
- まとめのポイント"""
    response = model.generate_content(prompt)
    return response.text
