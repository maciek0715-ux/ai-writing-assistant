from config import get_model

def generate_titles(
    content_description: str,
    content_type: str,
    tone: str,
    count: int,
    language: str,
) -> str:
    model = get_model(temperature=0.9)
    prompt = f"""以下の条件でタイトル・見出し候補を生成してください。

## 条件
- コンテンツの内容: {content_description}
- コンテンツの種類: {content_type}
- 文体・トーン: {tone}
- 生成数: {count}個
- 言語: {language}

## 要件
- クリック率が高くなるような魅力的なタイトルを生成する
- 数字、感情訴求、問いかけなど様々なアプローチを使う
- 各タイトルに短いコメント（なぜ効果的か）を付ける

タイトル候補を出力してください。"""
    response = model.generate_content(prompt)
    return response.text


def generate_headings(article_topic: str, structure: str, language: str) -> str:
    model = get_model(temperature=0.8)
    prompt = f"""以下の条件で記事の見出し構成を生成してください。

## 条件
- 記事テーマ: {article_topic}
- 構成タイプ: {structure}
- 言語: {language}

H1〜H3レベルの見出し構成をMarkdown形式で出力してください。"""
    response = model.generate_content(prompt)
    return response.text
