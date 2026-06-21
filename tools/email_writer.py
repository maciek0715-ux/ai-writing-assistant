from config import get_model

def generate_email_reply(
    original_email: str,
    reply_intent: str,
    tone: str,
    language: str,
    additional_notes: str,
) -> str:
    model = get_model(temperature=0.6)
    notes_line = f"\n- 追加指示: {additional_notes}" if additional_notes else ""
    prompt = f"""あなたはプロのビジネスライターです。以下の受信メールに対する返信文を作成してください。

## 受信メール
{original_email}

## 返信の条件
- 返信の意図・内容: {reply_intent}
- 文体・トーン: {tone}
- 言語: {language}{notes_line}

## 要件
- 適切な挨拶から始める
- 相手のメールの内容を踏まえた返信にする
- 明確で簡潔な文章にする
- 適切な結びで終わる
- 件名も提案する

返信メールを作成してください。"""
    response = model.generate_content(prompt)
    return response.text


def compose_new_email(
    purpose: str,
    recipient: str,
    tone: str,
    language: str,
    key_points: str,
) -> str:
    model = get_model(temperature=0.65)
    prompt = f"""あなたはプロのビジネスライターです。以下の条件で新規メールを作成してください。

## 条件
- 目的: {purpose}
- 宛先（相手の立場）: {recipient}
- 文体・トーン: {tone}
- 言語: {language}
- 伝えたい主なポイント: {key_points}

件名と本文を作成してください。"""
    response = model.generate_content(prompt)
    return response.text
