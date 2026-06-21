from config import get_model

def proofread_and_correct(text: str, language: str) -> str:
    model = get_model(temperature=0.3)
    prompt = f"""以下のテキストの文法・表現・誤字脱字を校正してください。

## テキスト
{text}

## 条件
- 言語: {language}
- 誤りを修正し、自然な表現に整える
- 修正箇所と理由を明示する

以下の形式で出力してください：

**校正済みテキスト:**
[修正後のテキスト全文]

**修正箇所:**
- [修正前] → [修正後]: [理由]
（複数ある場合は箇条書きで列挙）"""
    response = model.generate_content(prompt)
    return response.text


def rewrite_with_tone(text: str, target_tone: str, language: str) -> str:
    model = get_model(temperature=0.7)
    prompt = f"""以下のテキストを指定されたトーン・文体に書き直してください。

## 元のテキスト
{text}

## 条件
- 目標トーン: {target_tone}
- 言語: {language}
- 元の意味・内容を保ちながら文体のみ変える

書き直したテキストのみを出力してください。"""
    response = model.generate_content(prompt)
    return response.text


def expand_text(text: str, target_length: str, language: str) -> str:
    model = get_model(temperature=0.7)
    prompt = f"""以下の短いテキストを膨らませてください。

## 元のテキスト
{text}

## 条件
- 目標の長さ: {target_length}
- 言語: {language}
- 元の内容を基に、具体例・背景・詳細を追加して充実させる

拡張したテキストを出力してください。"""
    response = model.generate_content(prompt)
    return response.text
