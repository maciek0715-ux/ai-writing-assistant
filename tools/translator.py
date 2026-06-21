from config import get_model

LANGUAGES = [
    "日本語", "英語", "中国語（簡体字）", "中国語（繁体字）",
    "韓国語", "フランス語", "ドイツ語", "スペイン語",
    "ポルトガル語", "イタリア語", "ロシア語", "アラビア語",
]

def translate_text(text: str, target_language: str, preserve_format: bool) -> str:
    model = get_model(temperature=0.2)
    format_note = "元のMarkdownや改行などの書式を保持してください。" if preserve_format else ""
    prompt = f"""以下のテキストを{target_language}に翻訳してください。

## テキスト
{text}

## 条件
- 自然で流暢な{target_language}に翻訳する
- 意味や文脈を正確に伝える
- 文化的なニュアンスにも配慮する
{format_note}

翻訳文のみを出力してください。"""
    response = model.generate_content(prompt)
    return response.text


def detect_and_translate(text: str, target_language: str) -> str:
    model = get_model(temperature=0.2)
    prompt = f"""以下のテキストの言語を検出し、{target_language}に翻訳してください。

## テキスト
{text}

以下の形式で出力してください：
**検出言語:** [言語名]

**翻訳:**
[翻訳文]"""
    response = model.generate_content(prompt)
    return response.text
