import streamlit as st
from config import is_api_key_set, GEMINI_API_KEY
import os
import re
from google.api_core.exceptions import ResourceExhausted

def _show_quota_error(e: ResourceExhausted):
    msg = str(e)
    match = re.search(r"(\d+(?:\.\d+)?)\s*秒後に再試行", msg)
    if match:
        wait = int(float(match.group(1)))
        st.error(f"⚠️ APIの無料枠の上限に達しました。約 {wait} 秒後に再試行してください。")
    else:
        st.error("⚠️ APIの無料枠の上限に達しました。しばらく待ってから再試行してください。")

st.set_page_config(
    page_title="AI ライティングツール",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CSS ---
st.markdown("""
<style>
    .main-header {
        font-size: 2rem;
        font-weight: 700;
        color: #1a1a2e;
        margin-bottom: 0.25rem;
    }
    .sub-header {
        color: #555;
        font-size: 0.95rem;
        margin-bottom: 1.5rem;
    }
    .tool-card {
        background: #f8f9fa;
        border-radius: 8px;
        padding: 1rem;
        margin-bottom: 0.5rem;
    }
    .result-box {
        background: #ffffff;
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        padding: 1.25rem;
    }
    .stButton > button {
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)


# --- API Key 設定 ---
def api_key_section():
    with st.sidebar:
        st.markdown("### ⚙️ 設定")
        if is_api_key_set():
            st.caption("✅ APIキーは設定済みです")
        api_key_input = st.text_input(
            "Gemini API キー",
            value="",
            type="password",
            placeholder="設定済みの場合は空のままで構いません",
            help=".envファイルに GEMINI_API_KEY を設定するか、ここに直接入力してください。入力欄には既存のキーは表示されません。",
        )
        if api_key_input:
            os.environ["GEMINI_API_KEY"] = api_key_input
            import config
            config.GEMINI_API_KEY = api_key_input
            st.success("APIキーを設定しました")
        st.divider()


# --- サイドバーナビゲーション ---
TOOLS = {
    "🏠 ホーム": "home",
    "📝 ブログ記事執筆": "blog",
    "📧 メール作成・返信": "email",
    "📋 文章要約": "summary",
    "🌐 翻訳": "translate",
    "✏️ 文章校正・リライト": "rewrite",
    "🎯 タイトル・見出し生成": "title",
    "📱 SNS投稿文生成": "social",
}

with st.sidebar:
    st.markdown("## ✍️ AI ライティング")
    selected = st.radio(
        "ツールを選択",
        list(TOOLS.keys()),
        label_visibility="collapsed",
    )
    st.divider()

api_key_section()

tool = TOOLS[selected]

# ==============================
# ホーム画面
# ==============================
if tool == "home":
    st.markdown('<div class="main-header">✍️ AI ライティングツール</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Gemini AIを活用した個人用ライティングアシスタント</div>', unsafe_allow_html=True)

    if not is_api_key_set():
        st.warning("⚠️ サイドバーから Gemini API キーを設定してください。")

    cols = st.columns(2)
    tool_descriptions = [
        ("📝", "ブログ記事執筆", "テーマ・トーン・文字数を指定して高品質なブログ記事を自動生成"),
        ("📧", "メール作成・返信", "受信メールへの返信文や新規メールをビジネスマナーに沿って作成"),
        ("📋", "文章要約", "長文を簡潔に要約。箇条書き・段落など複数スタイルに対応"),
        ("🌐", "翻訳", "12言語対応の高精度翻訳。書式保持オプションあり"),
        ("✏️", "文章校正・リライト", "誤字脱字の修正・文体変換・文章の拡張に対応"),
        ("🎯", "タイトル・見出し生成", "クリック率の高いタイトルや記事の見出し構成を生成"),
        ("📱", "SNS投稿文生成", "X・Instagram・LinkedIn等のプラットフォームに最適化した投稿文を生成"),
    ]
    for i, (icon, name, desc) in enumerate(tool_descriptions):
        with cols[i % 2]:
            st.markdown(f"""
<div class="tool-card">
    <strong>{icon} {name}</strong><br>
    <small style="color:#666;">{desc}</small>
</div>""", unsafe_allow_html=True)

    st.info("👈 左のサイドバーからツールを選択して始めてください。")

# ==============================
# ブログ記事執筆
# ==============================
elif tool == "blog":
    st.markdown("## 📝 ブログ記事執筆")
    tab1, tab2 = st.tabs(["記事生成", "アウトライン作成"])

    with tab1:
        col1, col2 = st.columns([1, 1])
        with col1:
            topic = st.text_input("テーマ *", placeholder="例: 初心者向けPythonの学習方法")
            tone = st.selectbox("文体・トーン", ["わかりやすく・親しみやすく", "プロフェッショナル・フォーマル", "カジュアル・砕けた", "エモーショナル・共感重視", "論理的・データ重視"])
            target_audience = st.text_input("ターゲット読者", placeholder="例: プログラミング初心者、20〜30代社会人")
        with col2:
            word_count = st.slider("目標文字数", 500, 5000, 1500, 250)
            keywords = st.text_input("SEOキーワード（任意）", placeholder="例: Python, 学習, 初心者")
            language = st.selectbox("言語", ["日本語", "英語", "中国語（簡体字）", "韓国語", "フランス語", "スペイン語"])

        if st.button("✨ 記事を生成する", type="primary", disabled=not topic):
            if not is_api_key_set():
                st.error("APIキーが設定されていません。")
            else:
                try:
                    with st.spinner("記事を執筆中..."):
                        from tools.blog_writer import generate_blog_post
                        result = generate_blog_post(topic, tone, target_audience, word_count, keywords, language)
                    st.markdown("### 生成された記事")
                    st.markdown(result)
                    st.download_button("📥 Markdownでダウンロード", result, file_name="blog_post.md", mime="text/markdown")
                except ResourceExhausted as e:
                    _show_quota_error(e)

    with tab2:
        topic_outline = st.text_input("テーマ *", placeholder="例: リモートワークの生産性を上げる方法", key="outline_topic")
        lang_outline = st.selectbox("言語", ["日本語", "英語"], key="outline_lang")
        if st.button("📐 アウトラインを作成", type="primary", disabled=not topic_outline):
            if not is_api_key_set():
                st.error("APIキーが設定されていません。")
            else:
                try:
                    with st.spinner("アウトライン作成中..."):
                        from tools.blog_writer import generate_blog_outline
                        result = generate_blog_outline(topic_outline, lang_outline)
                    st.markdown("### アウトライン")
                    st.markdown(result)
                except ResourceExhausted as e:
                    _show_quota_error(e)

# ==============================
# メール作成・返信
# ==============================
elif tool == "email":
    st.markdown("## 📧 メール作成・返信")
    tab1, tab2 = st.tabs(["返信メール", "新規メール"])

    with tab1:
        original_email = st.text_area("受信メール *", height=200, placeholder="返信したいメールの本文を貼り付けてください")
        col1, col2 = st.columns(2)
        with col1:
            reply_intent = st.text_area("返信の意図・内容 *", height=100, placeholder="例: 会議の日程を承諾し、資料の準備について確認したい")
            tone_reply = st.selectbox("文体", ["丁寧・ビジネス", "カジュアル・友好的", "簡潔・要点のみ", "フォーマル・格式ばった"])
        with col2:
            language_reply = st.selectbox("言語", ["日本語", "英語", "中国語（簡体字）", "韓国語"], key="email_reply_lang")
            additional_notes = st.text_area("追加指示（任意）", height=100, placeholder="例: 添付ファイルについて言及する、締め切りを確認する")

        if st.button("✉️ 返信文を生成", type="primary", disabled=not (original_email and reply_intent)):
            if not is_api_key_set():
                st.error("APIキーが設定されていません。")
            else:
                try:
                    with st.spinner("返信文を作成中..."):
                        from tools.email_writer import generate_email_reply
                        result = generate_email_reply(original_email, reply_intent, tone_reply, language_reply, additional_notes)
                    st.markdown("### 生成された返信メール")
                    st.text_area("コピー用", result, height=300)
                except ResourceExhausted as e:
                    _show_quota_error(e)

    with tab2:
        col1, col2 = st.columns(2)
        with col1:
            purpose = st.text_input("メールの目的 *", placeholder="例: 商品の問い合わせ、面接の日程調整")
            recipient = st.text_input("宛先の立場 *", placeholder="例: 取引先の営業担当者、採用担当者")
            tone_new = st.selectbox("文体", ["丁寧・ビジネス", "カジュアル・友好的", "簡潔・要点のみ", "フォーマル・格式ばった"], key="new_email_tone")
        with col2:
            key_points = st.text_area("伝えたいポイント *", height=150, placeholder="例:\n- 先日の会議のお礼\n- 提案書の確認依頼\n- 次回ミーティングの日程調整")
            language_new = st.selectbox("言語", ["日本語", "英語", "中国語（簡体字）", "韓国語"], key="new_email_lang")

        if st.button("✉️ メールを作成", type="primary", disabled=not (purpose and recipient and key_points)):
            if not is_api_key_set():
                st.error("APIキーが設定されていません。")
            else:
                try:
                    with st.spinner("メールを作成中..."):
                        from tools.email_writer import compose_new_email
                        result = compose_new_email(purpose, recipient, tone_new, language_new, key_points)
                    st.markdown("### 生成されたメール")
                    st.text_area("コピー用", result, height=300)
                except ResourceExhausted as e:
                    _show_quota_error(e)

# ==============================
# 文章要約
# ==============================
elif tool == "summary":
    st.markdown("## 📋 文章要約")
    tab1, tab2 = st.tabs(["要約", "重要ポイント抽出"])

    with tab1:
        text_to_summarize = st.text_area("要約するテキスト *", height=250, placeholder="要約したい文章を貼り付けてください")
        col1, col2, col3 = st.columns(3)
        with col1:
            summary_style = st.selectbox("要約スタイル", ["段落形式", "箇条書き", "1文要約", "FAQ形式", "ツイート形式（短文）"])
        with col2:
            length = st.selectbox("長さ", ["短め（100〜200字）", "標準（200〜400字）", "詳細（400〜800字）"])
        with col3:
            language_sum = st.selectbox("出力言語", ["日本語", "英語", "中国語（簡体字）", "韓国語"])
        focus = st.text_input("注目する観点（任意）", placeholder="例: コスト面、技術的なリスク、スケジュール")

        if st.button("📋 要約する", type="primary", disabled=not text_to_summarize):
            if not is_api_key_set():
                st.error("APIキーが設定されていません。")
            else:
                try:
                    with st.spinner("要約中..."):
                        from tools.summarizer import summarize_text
                        result = summarize_text(text_to_summarize, summary_style, length, language_sum, focus)
                    st.markdown("### 要約結果")
                    st.markdown(result)
                    st.download_button("📥 テキストでダウンロード", result, file_name="summary.txt")
                except ResourceExhausted as e:
                    _show_quota_error(e)

    with tab2:
        text_key = st.text_area("テキスト *", height=250, placeholder="重要ポイントを抽出したい文章を貼り付けてください", key="key_points_text")
        lang_key = st.selectbox("出力言語", ["日本語", "英語"], key="key_lang")
        if st.button("🔍 重要ポイントを抽出", type="primary", disabled=not text_key):
            if not is_api_key_set():
                st.error("APIキーが設定されていません。")
            else:
                try:
                    with st.spinner("抽出中..."):
                        from tools.summarizer import extract_key_points
                        result = extract_key_points(text_key, lang_key)
                    st.markdown("### 重要ポイント")
                    st.markdown(result)
                except ResourceExhausted as e:
                    _show_quota_error(e)

# ==============================
# 翻訳
# ==============================
elif tool == "translate":
    st.markdown("## 🌐 翻訳")
    tab1, tab2 = st.tabs(["翻訳", "言語検出 + 翻訳"])

    from tools.translator import LANGUAGES

    with tab1:
        text_to_translate = st.text_area("翻訳するテキスト *", height=200, placeholder="翻訳したいテキストを入力してください")
        col1, col2 = st.columns(2)
        with col1:
            target_lang = st.selectbox("翻訳先言語", LANGUAGES)
        with col2:
            preserve_format = st.checkbox("書式を保持する（Markdown等）", value=True)

        if st.button("🌐 翻訳する", type="primary", disabled=not text_to_translate):
            if not is_api_key_set():
                st.error("APIキーが設定されていません。")
            else:
                try:
                    with st.spinner("翻訳中..."):
                        from tools.translator import translate_text
                        result = translate_text(text_to_translate, target_lang, preserve_format)
                    col_orig, col_trans = st.columns(2)
                    with col_orig:
                        st.markdown("**元のテキスト**")
                        st.text_area("", text_to_translate, height=200, disabled=True, key="orig_disp")
                    with col_trans:
                        st.markdown(f"**翻訳結果（{target_lang}）**")
                        st.text_area("", result, height=200, key="trans_disp")
                    st.download_button("📥 翻訳結果をダウンロード", result, file_name="translation.txt")
                except ResourceExhausted as e:
                    _show_quota_error(e)

    with tab2:
        text_detect = st.text_area("テキスト *", height=200, placeholder="言語を自動検出して翻訳します", key="detect_text")
        target_lang_detect = st.selectbox("翻訳先言語", LANGUAGES, key="detect_target")
        if st.button("🔍 検出 & 翻訳", type="primary", disabled=not text_detect):
            if not is_api_key_set():
                st.error("APIキーが設定されていません。")
            else:
                try:
                    with st.spinner("検出・翻訳中..."):
                        from tools.translator import detect_and_translate
                        result = detect_and_translate(text_detect, target_lang_detect)
                    st.markdown("### 結果")
                    st.markdown(result)
                except ResourceExhausted as e:
                    _show_quota_error(e)

# ==============================
# 文章校正・リライト
# ==============================
elif tool == "rewrite":
    st.markdown("## ✏️ 文章校正・リライト")
    tab1, tab2, tab3 = st.tabs(["校正・誤り修正", "文体変換", "文章拡張"])

    with tab1:
        text_proof = st.text_area("校正するテキスト *", height=200, placeholder="校正したい文章を入力してください")
        lang_proof = st.selectbox("言語", ["日本語", "英語", "中国語（簡体字）"])
        if st.button("🔎 校正する", type="primary", disabled=not text_proof):
            if not is_api_key_set():
                st.error("APIキーが設定されていません。")
            else:
                try:
                    with st.spinner("校正中..."):
                        from tools.rewriter import proofread_and_correct
                        result = proofread_and_correct(text_proof, lang_proof)
                    st.markdown("### 校正結果")
                    st.markdown(result)
                except ResourceExhausted as e:
                    _show_quota_error(e)

    with tab2:
        text_tone = st.text_area("元のテキスト *", height=200, placeholder="文体を変えたい文章を入力してください")
        col1, col2 = st.columns(2)
        with col1:
            target_tone = st.selectbox("目標の文体", [
                "丁寧・ビジネス調",
                "カジュアル・友達感覚",
                "フォーマル・格式ばった",
                "簡潔・箇条書き的",
                "情熱的・エモーショナル",
                "学術的・論文調",
                "親しみやすい・ブログ調",
            ])
        with col2:
            lang_tone = st.selectbox("言語", ["日本語", "英語"], key="tone_lang")
        if st.button("✏️ 文体変換する", type="primary", disabled=not text_tone):
            if not is_api_key_set():
                st.error("APIキーが設定されていません。")
            else:
                try:
                    with st.spinner("変換中..."):
                        from tools.rewriter import rewrite_with_tone
                        result = rewrite_with_tone(text_tone, target_tone, lang_tone)
                    col_orig, col_new = st.columns(2)
                    with col_orig:
                        st.markdown("**元のテキスト**")
                        st.text_area("", text_tone, height=200, disabled=True, key="tone_orig")
                    with col_new:
                        st.markdown(f"**変換後（{target_tone}）**")
                        st.text_area("", result, height=200, key="tone_result")
                except ResourceExhausted as e:
                    _show_quota_error(e)

    with tab3:
        text_expand = st.text_area("拡張するテキスト *", height=150, placeholder="膨らませたい短い文章・メモを入力してください")
        col1, col2 = st.columns(2)
        with col1:
            target_len = st.selectbox("目標の長さ", ["200〜400文字", "400〜800文字", "800〜1500文字", "1500〜3000文字"])
        with col2:
            lang_expand = st.selectbox("言語", ["日本語", "英語"], key="expand_lang")
        if st.button("📈 文章を拡張する", type="primary", disabled=not text_expand):
            if not is_api_key_set():
                st.error("APIキーが設定されていません。")
            else:
                try:
                    with st.spinner("拡張中..."):
                        from tools.rewriter import expand_text
                        result = expand_text(text_expand, target_len, lang_expand)
                    st.markdown("### 拡張結果")
                    st.markdown(result)
                    st.download_button("📥 ダウンロード", result, file_name="expanded_text.txt")
                except ResourceExhausted as e:
                    _show_quota_error(e)

# ==============================
# タイトル・見出し生成
# ==============================
elif tool == "title":
    st.markdown("## 🎯 タイトル・見出し生成")
    tab1, tab2 = st.tabs(["タイトル生成", "見出し構成生成"])

    with tab1:
        content_desc = st.text_area("コンテンツの内容 *", height=120, placeholder="例: Pythonを使ったデータ分析の入門ガイド。初心者向けに基礎から解説する記事")
        col1, col2, col3 = st.columns(3)
        with col1:
            content_type = st.selectbox("コンテンツの種類", ["ブログ記事", "YouTube動画", "SNS投稿", "メルマガ", "プレスリリース", "ランディングページ"])
        with col2:
            tone_title = st.selectbox("トーン", ["興味を引く・クリック重視", "権威的・専門的", "親しみやすい・カジュアル", "緊急性・限定感", "データ・数字重視"])
        with col3:
            count = st.slider("生成数", 3, 10, 5)
        lang_title = st.selectbox("言語", ["日本語", "英語", "中国語（簡体字）"])
        if st.button("✨ タイトルを生成", type="primary", disabled=not content_desc):
            if not is_api_key_set():
                st.error("APIキーが設定されていません。")
            else:
                try:
                    with st.spinner("生成中..."):
                        from tools.title_generator import generate_titles
                        result = generate_titles(content_desc, content_type, tone_title, count, lang_title)
                    st.markdown("### タイトル候補")
                    st.markdown(result)
                except ResourceExhausted as e:
                    _show_quota_error(e)

    with tab2:
        article_topic = st.text_input("記事テーマ *", placeholder="例: 副業で月10万円稼ぐ方法")
        col1, col2 = st.columns(2)
        with col1:
            structure = st.selectbox("構成タイプ", [
                "問題提起→解決策型",
                "ステップバイステップ型",
                "メリット・デメリット比較型",
                "FAQ形式",
                "ランキング・リスト型",
                "ストーリー型",
            ])
        with col2:
            lang_heading = st.selectbox("言語", ["日本語", "英語"], key="heading_lang")
        if st.button("📐 見出し構成を生成", type="primary", disabled=not article_topic):
            if not is_api_key_set():
                st.error("APIキーが設定されていません。")
            else:
                try:
                    with st.spinner("生成中..."):
                        from tools.title_generator import generate_headings
                        result = generate_headings(article_topic, structure, lang_heading)
                    st.markdown("### 見出し構成")
                    st.markdown(result)
                except ResourceExhausted as e:
                    _show_quota_error(e)

# ==============================
# SNS投稿文生成
# ==============================
elif tool == "social":
    st.markdown("## 📱 SNS投稿文生成")
    tab1, tab2 = st.tabs(["投稿文生成", "コンテンツ転用"])

    from tools.social_media import PLATFORMS

    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            sns_topic = st.text_area("投稿テーマ・内容 *", height=120, placeholder="例: 新しいカフェをオープンしました。コーヒーにこだわったお店です。")
            platform = st.selectbox("プラットフォーム", list(PLATFORMS.keys()))
        with col2:
            tone_sns = st.selectbox("トーン", ["フレンドリー・親しみやすい", "プロフェッショナル", "ユーモラス・面白い", "インスピレーショナル", "情報提供・教育的"])
            cta = st.text_input("CTA（任意）", placeholder="例: プロフィールのリンクから予約、コメントで感想を教えてください")
            lang_sns = st.selectbox("言語", ["日本語", "英語", "中国語（簡体字）"])

        if platform in PLATFORMS:
            st.info(f"📊 {platform}の文字数上限: {PLATFORMS[platform]['char_limit']}文字")

        if st.button("📱 投稿文を生成", type="primary", disabled=not sns_topic):
            if not is_api_key_set():
                st.error("APIキーが設定されていません。")
            else:
                try:
                    with st.spinner("生成中..."):
                        from tools.social_media import generate_social_post
                        result = generate_social_post(sns_topic, platform, tone_sns, cta, lang_sns)
                    st.markdown("### 投稿文案")
                    st.markdown(result)
                except ResourceExhausted as e:
                    _show_quota_error(e)

    with tab2:
        original_content = st.text_area("元のコンテンツ *", height=200, placeholder="ブログ記事・メルマガ・プレスリリースなど、転用したいコンテンツを貼り付けてください")
        col1, col2 = st.columns(2)
        with col1:
            target_platform = st.selectbox("転用先プラットフォーム", list(PLATFORMS.keys()), key="repurpose_platform")
        with col2:
            lang_repurpose = st.selectbox("言語", ["日本語", "英語"], key="repurpose_lang")
        if st.button("🔄 コンテンツを転用", type="primary", disabled=not original_content):
            if not is_api_key_set():
                st.error("APIキーが設定されていません。")
            else:
                try:
                    with st.spinner("転用中..."):
                        from tools.social_media import repurpose_content
                        result = repurpose_content(original_content, target_platform, lang_repurpose)
                    st.markdown("### 転用投稿文")
                    st.markdown(result)
                except ResourceExhausted as e:
                    _show_quota_error(e)
