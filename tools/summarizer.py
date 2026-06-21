from config import get_model

def summarize_text(
    text: str,
    summary_style: str,
    length: str,
    language: str,
    focus: str,
) -> str:
    model = get_model(temperature=0.4)
    focus_line = f"\n- 注目すべき観点: {focus}" if focus else ""
    prompt = f"""以下のテキストを要約してください。

## テキスト
{text}

## 要約条件
- スタイル: {summary_style}
- 長さ: {length}
- 出力言語: {language}{focus_line}

要約を出力してください。"""
    response = model.generate_content(prompt)
    return response.text


def extract_key_points(text: str, language: str) -> str:
    model = get_model(temperature=0.3)
    prompt = f"""以下のテキストから重要なポイントを箇条書きで抽出してください。

## テキスト
{text}

## 条件
- 出力言語: {language}
- 最も重要な5〜8つのポイントを抽出する
- 各ポイントは簡潔に1〜2文で表現する
- 優先度順に並べる

重要ポイントを抽出してください。"""
    response = model.generate_content(prompt)
    return response.text
