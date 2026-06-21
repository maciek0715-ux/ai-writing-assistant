from config import get_model

PLATFORMS = {
    "X（Twitter）": {"char_limit": 280, "note": "ハッシュタグを2〜3個含める"},
    "Instagram": {"char_limit": 2200, "note": "絵文字とハッシュタグを効果的に使う"},
    "LinkedIn": {"char_limit": 3000, "note": "プロフェッショナルなトーンで書く"},
    "Facebook": {"char_limit": 63206, "note": "エンゲージメントを促す内容にする"},
    "Threads": {"char_limit": 500, "note": "カジュアルで会話的なトーンにする"},
}

def generate_social_post(
    topic: str,
    platform: str,
    tone: str,
    call_to_action: str,
    language: str,
) -> str:
    model = get_model(temperature=0.85)
    platform_info = PLATFORMS.get(platform, {"char_limit": 500, "note": ""})
    cta_line = f"\n- CTA（行動喚起）: {call_to_action}" if call_to_action else ""
    prompt = f"""以下の条件でSNS投稿文を作成してください。

## 条件
- 投稿テーマ: {topic}
- プラットフォーム: {platform}（文字数上限: {platform_info['char_limit']}文字）
- 文体・トーン: {tone}
- プラットフォーム特性: {platform_info['note']}{cta_line}
- 言語: {language}

## 要件
- プラットフォームの特性に合った投稿にする
- 最初の一文でスクロールを止める工夫をする
- 適切なハッシュタグを提案する

投稿文案を3パターン作成してください。各案の最後に使用文字数を表示してください。"""
    response = model.generate_content(prompt)
    return response.text


def repurpose_content(original_content: str, target_platform: str, language: str) -> str:
    model = get_model(temperature=0.8)
    platform_info = PLATFORMS.get(target_platform, {"char_limit": 500, "note": ""})
    prompt = f"""以下のコンテンツを{target_platform}用に最適化した投稿文に変換してください。

## 元のコンテンツ
{original_content}

## 条件
- プラットフォーム: {target_platform}（文字数上限: {platform_info['char_limit']}文字）
- 特性: {platform_info['note']}
- 言語: {language}

最適化した投稿文を出力してください。"""
    response = model.generate_content(prompt)
    return response.text
