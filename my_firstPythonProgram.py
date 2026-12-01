import streamlit as st

from ollama_local import get_ollama_response
st.title("智聊机器人")
st.divider()
if 'message' not in st.session_state:
    st.session_state['message'] =  [{'role': 'assistant', 'content': '你好,我是你的智聊机器人'}]
for message in st.session_state['message']:
    st.chat_message(message['role']).write(message['content'])

prompt = st.chat_input('请输入内容')

if prompt:
    u = st.chat_message('user')
    f = st.chat_message('ai')
    u.write(prompt)
    st.session_state['message'].append({'role': 'user', 'content': prompt})
    with st.spinner('思考中'):
        response = get_ollama_response(st.session_state['message'])
    f.write(response)
    st.session_state['message'].append({'role': 'assistant', 'content': response})
# TODO 与 ollama对接，完成后端开发内容




