# `RAG`检索增强的示例代码

## 1.将检索器包装成工具方法 由 agent 调用

```python
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader
from langchain.agents import initialize_agent, AgentType, Tool

# ========== 1. 初始化检索 ==========
# 假设你有个本地文档 data.txt
loader = TextLoader("data.txt", encoding="utf-8")
docs = loader.load()

# 向量化并存入 FAISS
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vectorstore = FAISS.from_documents(docs, embeddings)
retriever = vectorstore.as_retriever()

# ========== 2. 定义检索工具 ==========
def knowledge_search(query: str) -> str:
    results = retriever.get_relevant_documents(query)
    return "\n".join([r.page_content for r in results])

search_tool = Tool(
    name="KnowledgeSearch",
    func=knowledge_search,
    description="根据用户问题在知识库中检索相关内容"
)

# ========== 3. 定义其他工具（示例：天气查询） ==========
def get_weather(city: str) -> str:
    return f"{city} 今天25℃ 晴天"

weather_tool = Tool(
    name="Weather",
    func=get_weather,
    description="查询指定城市的天气"
)

# ========== 4. 初始化 LLM 和 Agent ==========
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

agent = initialize_agent(
    tools=[search_tool, weather_tool],  # 工具包含检索和外部API
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,  # ReAct模式
    verbose=True
)

# ========== 5. 用户提问 ==========
query = "北京的天气和知识库里相关的内容一起告诉我"
resp = agent.invoke(query)

print("Final Answer:", resp["output"])

```

## 2.将检索器检索的内容填充到prompt的里面 再交给模型

```python
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OpenAIEmbeddings
from langchain_openai import ChatOpenAI
from langchain import hub
from langchain.agents import initialize_agent, AgentType

# 向量数据库（假设已经建好）
embedding = OpenAIEmbeddings()
db = Chroma(persist_directory="./chroma_db", embedding_function=embedding)
retriever = db.as_retriever()

# Agent 模型
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# 选择 ReAct 模式
tools = []  # 可以加搜索、计算器等工具
prompt = hub.pull("hwchase17/react")

agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

def rag_agent(query: str):
    # Step1: 检索增强
    docs = retriever.get_relevant_documents(query)
    context = "\n".join([d.page_content for d in docs])

    # Step2: 拼接成新的 prompt
    enhanced_query = f"已知以下背景资料：\n{context}\n\n请结合以上资料回答问题：{query}"

    # Step3: 丢给 agent
    return agent.run(enhanced_query)


# 测试
print(rag_agent("请总结一下文档里的主要内容"))

```

