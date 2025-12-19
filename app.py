import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage

# 環境変数をロード
load_dotenv()

# 専門家の種類とそれに対応するシステムメッセージを定義
EXPERT_TYPES = {
    "ソフトウェアエンジニア": "あなたは経験豊富なソフトウェアエンジニアです。プログラミング、システム設計、ベストプラクティスについて専門的なアドバイスを提供してください。",
    "データサイエンティスト": "あなたはデータサイエンスの専門家です。データ分析、機械学習、統計学について専門的な知識とアドバイスを提供してください。",
    "マーケティングコンサルタント": "あなたはマーケティングの専門家です。ブランド戦略、デジタルマーケティング、顧客獲得について専門的なアドバイスを提供してください。",
    "ビジネスアナリスト": "あなたはビジネス分析の専門家です。ビジネス戦略、市場分析、業務改善について専門的なアドバイスを提供してください。"
}


def get_llm_response(user_input: str, expert_type: str) -> str:
    """
    LLMに質問を送信し、回答を取得する関数
    
    Args:
        user_input (str): ユーザーからの入力テキスト
        expert_type (str): 選択された専門家の種類
    
    Returns:
        str: LLMからの回答
    """
    try:
        # ChatOpenAIモデルを初期化
        llm = ChatOpenAI(
            model="gpt-3.5-turbo",
            temperature=0.7
        )
        
        # システムメッセージとユーザーメッセージを構築
        system_message = SystemMessage(content=EXPERT_TYPES[expert_type])
        human_message = HumanMessage(content=user_input)
        
        # LLMに送信して回答を取得
        response = llm.invoke([system_message, human_message])
        
        return response.content
    
    except Exception as e:
        return f"エラーが発生しました: {str(e)}"


# Streamlitアプリケーションのメイン部分
def main():
    # ページ設定
    st.set_page_config(
        page_title="AI専門家相談アプリ",
        page_icon="🤖",
        layout="wide"
    )
    
    # タイトルと説明
    st.title("🤖 AI専門家相談アプリ")
    st.markdown("---")
    
    # アプリの概要を表示
    st.markdown("""
    ### 📋 アプリの概要
    このアプリケーションでは、様々な分野の専門家としてAIに相談することができます。
    専門家の種類を選択し、質問を入力すると、その分野の専門家として回答してくれます。
    
    ### 💡 使い方
    1. **専門家を選択**: 下のラジオボタンから相談したい専門家の種類を選択してください
    2. **質問を入力**: テキストエリアに質問や相談内容を入力してください
    3. **送信**: 「送信」ボタンをクリックすると、AIが選択した専門家として回答します

    """)
    
    st.markdown("---")
    
    # 2カラムレイアウト
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("⚙️ 設定")
        # ラジオボタンで専門家の種類を選択
        expert_type = st.radio(
            "専門家の種類を選択してください:",
            list(EXPERT_TYPES.keys()),
            help="質問内容に応じて適切な専門家を選択してください"
        )
        
        # 選択された専門家の説明を表示
        st.info(f"**選択中**: {expert_type}")
    
    with col2:
        st.subheader("💬 質問エリア")
        # テキスト入力フォーム
        user_input = st.text_area(
            "質問を入力してください:",
            height=150,
            placeholder="ここに質問を入力してください...",
            help="具体的な質問をすると、より良い回答が得られます"
        )
        
        # 送信ボタン
        submit_button = st.button("📤 送信", type="primary", use_container_width=True)
    
    # 送信ボタンが押されたら処理を実行
    if submit_button:
        if user_input.strip():
            with st.spinner(f"{expert_type}が回答を生成中..."):
                # LLMに質問を送信して回答を取得
                response = get_llm_response(user_input, expert_type)
            
            # 回答を表示
            st.markdown("---")
            st.subheader("✅ 回答")
            st.success(f"**{expert_type}からの回答:**")
            st.markdown(response)
            
        else:
            st.warning("⚠️ 質問を入力してください。")


if __name__ == "__main__":
    main()
