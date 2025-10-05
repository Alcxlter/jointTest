from Internet.Internet_prompt import extract_question
from client.clientfactory import Clientfactory



# TODO
def InternetSearchChain(question, history):
    # 提取网站
    url = extract_question(question, history)

    # TODO 爬虫的工具

    # 爬虫返回的结果放入和用户的问题

    response = Clientfactory().get_client().chat_with_ai_stream()

    return response,url,True


