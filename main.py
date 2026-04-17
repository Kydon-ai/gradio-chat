# 导入gradio
import gradio as gr
# 导入langgraph
# from langgraph.graph import StateGraph, END
from openai import OpenAI
import os
from dotenv import load_dotenv


if gr.NO_RELOAD:
    print("第一次加载")
    _ = load_dotenv()  # 加载环境变量
    client = OpenAI(
        api_key=os.environ.get('DEEPSEEK_API_KEY'),
        base_url=os.environ.get('DEEPSEEK_API_BASE_URL'))


def yes(message, history):
    print("收到消息:", message)
    print("查看当前的历史", history)

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=history + [{"role": "user", "content": message}],
        stream=False
    )
    return response.choices[0].message.content


def vote(data: gr.LikeData):
    if data.liked:
        print("You upvoted this response: " + str(data.value))
    else:
        print("You downvoted this response: " + str(data.value))


with gr.Blocks(
    css="""
        #kydon-chatbot {
            height: calc(100vh - 50px - 34px - 60px) !important;
        }
    """) as demo:
    chatbot = gr.Chatbot(
        placeholder="<strong>Your Personal Yes-Man</strong><br>Ask Me Anything",
        elem_id="kydon-chatbot")
    chatbot.like(vote, None, None)
    gr.ChatInterface(fn=yes, chatbot=chatbot,
                     examples=["你好,我是Kydon!", "今天世界上有哪些有趣的事情?",
                               "今天的世界,AI发展到哪一步了呢?"],
                     title="Chatbot Created by Gradio",
                     )


if __name__ == "__main__":
    print("Hello, world!")
    demo.launch(server_port=3052)
