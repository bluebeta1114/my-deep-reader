import streamlit as st
import google.generativeai as genai

st.title("🧪 連線測試成功！")
st.write("如果你看到這個畫面，代表你的 Streamlit 環境已經架設好了。")

st.divider()

# 讓使用者輸入 Key 進行測試
api_key = st.text_input("請輸入 Google Gemini API Key 進行連線測試", type="password")

if st.button("🚀 發送測試訊號"):
    if not api_key:
        st.warning("⚠️ 請先輸入 API Key 喔！")
    else:
        try:
            # 設定 API
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-1.5-flash')
            
            with st.spinner('正在呼叫 Gemini...'):
                # 發送一個簡單的打招呼請求
                response = model.generate_content("你好！請用繁體中文簡短恭喜我完成部署，並給我一個鼓勵。")
                
                st.success("✅ API 連線成功！")
                st.info(f"Gemini 回應：\n\n {response.text}")
                
        except Exception as e:
            st.error(f"❌ 連線失敗，請檢查 Key 是否正確。\n錯誤訊息：{e}")